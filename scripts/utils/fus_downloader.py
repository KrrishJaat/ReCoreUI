#!/usr/bin/env python3
"""
Samsung FUS firmware downloader/decrypter (Malu Bifrost protocol).
Downloads .enc4 firmware from Samsung FUS and writes a decrypted ZIP.

Based on Malu Bifrost (Sane Hyuke) FusDownloadClient logic.
"""
from __future__ import annotations

import argparse
import hashlib
import http.cookiejar
import os
import re
import sys
import urllib.parse
import urllib.request
from typing import Optional

FUS_HOST = "https://neofussvr.sslcs.cdngc.net"
DOWNLOAD_HOST = "http://cloud-neofussvr.samsungmobile.com"
USER_AGENT = "SMART 2.0"
AUTH_KEY = bytes([
    0x42, 0x2e, 0x73, 0x73, 0x36, 0x17, 0xae, 0x2b,
    0x19, 0x89, 0x40, 0xfd, 0x4e, 0x32, 0xb0, 0xa5,
])
INITIAL_AUTH = 'FUS nonce="", signature="", nc="", type="", realm=""'


def _aes_ecb_encrypt_block(block: bytes, key: bytes) -> bytes:
    # AES-128-ECB single block (16 bytes)
    try:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
        return enc.update(block) + enc.finalize()
    except Exception:
        pass
    try:
        from Crypto.Cipher import AES  # type: ignore
        return AES.new(key, AES.MODE_ECB).encrypt(block)
    except Exception:
        pass
    # openssl fallback
    import subprocess
    p = subprocess.run(
        ["openssl", "enc", "-e", "-aes-128-ecb", "-nopad", "-K", key.hex()],
        input=block, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
    )
    return p.stdout


def _aes_ecb_decrypt(data: bytes, key: bytes) -> bytes:
    if len(data) % 16 != 0:
        raise ValueError("Encrypted data not aligned to 16 bytes")
    try:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        dec = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
        return dec.update(data) + dec.finalize()
    except Exception:
        pass
    try:
        from Crypto.Cipher import AES  # type: ignore
        return AES.new(key, AES.MODE_ECB).decrypt(data)
    except Exception:
        pass
    import subprocess
    p = subprocess.run(
        ["openssl", "enc", "-d", "-aes-128-ecb", "-nopad", "-K", key.hex()],
        input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
    )
    return p.stdout


def _md5(data: bytes) -> bytes:
    return hashlib.md5(data).digest()


def _logic_check(inp: str, nonce: str) -> str:
    out = []
    for ch in nonce:
        idx = ord(ch) & 0xF
        if idx < len(inp):
            out.append(inp[idx])
    return "".join(out)


def _tag(xml: str, name: str) -> Optional[str]:
    m = re.search(rf"<{re.escape(name)}><Data>([^<]+)</Data></{re.escape(name)}>", xml)
    return m.group(1) if m else None


def _status(xml: str) -> Optional[str]:
    m = re.search(r"<Status>([^<]+)</Status>", xml)
    return m.group(1) if m else None


class FusClient:
    def __init__(self) -> None:
        self.nonce = ""
        self.cookies: dict[str, str] = {}
        self.opener = urllib.request.build_opener()

    def _cookie_header(self) -> str:
        return "; ".join(f"{k}={v}" for k, v in self.cookies.items())

    def _auth_header(self) -> str:
        block = self.nonce[:16].ljust(16, "0").encode("utf-8")
        signature = _aes_ecb_encrypt_block(block, AUTH_KEY).hex()
        return f'FUS nonce="{self.nonce}", signature="{signature}", nc="", type="", realm="", newauth="1"'

    def _consume_headers(self, resp) -> None:
        # NONCE
        nonce = resp.headers.get("NONCE") or resp.headers.get("nonce")
        if nonce:
            self.nonce = nonce
        # cookies
        # urllib folds Set-Cookie badly; use get_all (returns None if absent)
        headers = getattr(resp.headers, "get_all", None)
        if headers:
            set_cookies = headers("Set-Cookie") or []
        else:
            raw = resp.headers.get("Set-Cookie")
            set_cookies = [raw] if raw else []
        for header in set_cookies:
            pair = header.split(";", 1)[0].strip()
            if "=" in pair:
                k, v = pair.split("=", 1)
                self.cookies[k] = v

    def _post(self, path: str, body: str, authenticated: bool) -> str:
        url = f"{FUS_HOST}/{path}"
        data = body.encode("utf-8")
        req = urllib.request.Request(url, data=data, method="POST")
        req.add_header("Authorization", self._auth_header() if authenticated else INITIAL_AUTH)
        req.add_header("User-Agent", USER_AGENT)
        req.add_header("Content-Type", "application/xml; charset=utf-8")
        if self.cookies:
            req.add_header("Cookie", self._cookie_header())
        try:
            with self.opener.open(req, timeout=120) as resp:
                self._consume_headers(resp)
                return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            # Still try to read body/headers for nonce
            try:
                self._consume_headers(e)
                return e.read().decode("utf-8", errors="replace")
            except Exception:
                raise

    def generate_nonce(self) -> None:
        self._post("NF_SmartDownloadGenerateNonce.do", "", authenticated=False)
        if not self.nonce:
            raise RuntimeError("Samsung server did not return a valid nonce.")

    def binary_inform(self, model: str, region: str, version: str) -> dict:
        if not self.nonce:
            self.generate_nonce()

        def normalize_version(v: str) -> str:
            parts = v.split("/")
            if len(parts) >= 4:
                return "/".join(parts[:4])
            if len(parts) == 3:
                return f"{parts[0]}/{parts[1]}/{parts[2]}/{parts[0]}"
            raise ValueError(f"Invalid firmware version: {v}")

        fw = normalize_version(version)

        def request_once() -> str:
            xml = (
                "<FUSMsg><FUSHdr><ProtoVer>1.0</ProtoVer><SessionID>0</SessionID><MsgID>1</MsgID></FUSHdr>"
                "<FUSBody><Put><CmdID>1</CmdID>"
                "<ACCESS_MODE><Data>1</Data></ACCESS_MODE>"
                "<BINARY_NATURE><Data>1</Data></BINARY_NATURE>"
                "<REQUEST_TYPE><Data>2</Data></REQUEST_TYPE>"
                f"<LOGIC_CHECK><Data>{_logic_check(fw, self.nonce)}</Data></LOGIC_CHECK>"
                f"<BINARY_SW_VERSION><Data>{fw}</Data></BINARY_SW_VERSION>"
                f"<BINARY_LOCAL_CODE><Data>{region}</Data></BINARY_LOCAL_CODE>"
                f"<BINARY_MODEL_NAME><Data>{model}</Data></BINARY_MODEL_NAME>"
                "</Put><Get><CmdID>2</CmdID><BINARY_SW_VERSION></BINARY_SW_VERSION></Get></FUSBody></FUSMsg>"
            )
            return self._post("NF_SmartDownloadBinaryInform.do", xml, authenticated=True)

        resp = request_once()
        if _status(resp) == "401":
            self.generate_nonce()
            resp = request_once()
        st = _status(resp)
        if st not in ("S00", "200"):
            raise RuntimeError(f"Samsung server rejected request (status {st}). Response: {resp[:300]}")

        file_name = _tag(resp, "BINARY_NAME")
        model_path = _tag(resp, "MODEL_PATH")
        size_str = _tag(resp, "BINARY_BYTE_SIZE")
        logic_value = _tag(resp, "LOGIC_VALUE_FACTORY") or _tag(resp, "LOGIC_VALUE_HOME")
        fw_version = _tag(resp, "BINARY_SW_VERSION") or fw
        if not file_name or not model_path or not size_str or not logic_value:
            raise RuntimeError(f"Incomplete binary inform response: {resp[:500]}")
        return {
            "file_name": file_name,
            "model_path": model_path,
            "size": int(size_str),
            "logic_value": logic_value,
            "version": fw_version,
        }

    def binary_init(self, info: dict) -> None:
        self.generate_nonce()
        base_name = info["file_name"].split(".", 1)[0]
        special = base_name[-16:] if len(base_name) > 16 else base_name
        xml = (
            "<FUSMsg><FUSHdr><ProtoVer>1.0</ProtoVer><SessionID>0</SessionID><MsgID>1</MsgID></FUSHdr>"
            "<FUSBody><Put>"
            f"<BINARY_NAME><Data>{info['file_name']}</Data></BINARY_NAME>"
            f"<LOGIC_CHECK><Data>{_logic_check(special, self.nonce)}</Data></LOGIC_CHECK>"
            "</Put></FUSBody></FUSMsg>"
        )
        resp = self._post("NF_SmartDownloadBinaryInitForMass.do", xml, authenticated=True)
        st = _status(resp)
        if st not in ("S00", "200"):
            raise RuntimeError(f"Failed to init download (status {st}). Response: {resp[:300]}")

    def download(self, info: dict, out_path: str) -> None:
        key_string = _logic_check(info["version"], info["logic_value"])
        key = _md5(key_string.encode("utf-8"))
        url = f"{DOWNLOAD_HOST}/NF_SmartDownloadBinaryForMass.do?file={info['model_path']}{info['file_name']}"
        req = urllib.request.Request(url, method="GET")
        req.add_header("Authorization", self._auth_header())
        req.add_header("User-Agent", USER_AGENT)
        if self.cookies:
            req.add_header("Cookie", self._cookie_header())

        total = info["size"]
        downloaded = 0
        pending = b""
        held_plain = b""
        chunk_size = 1024 * 1024

        tmp_path = out_path + ".part"
        os.makedirs(os.path.dirname(os.path.abspath(out_path)) or ".", exist_ok=True)
        with self.opener.open(req, timeout=300) as resp, open(tmp_path, "wb") as out:
            if resp.status not in (200,):
                raise RuntimeError(f"Download server returned HTTP {resp.status}")
            while True:
                buf = resp.read(chunk_size)
                if not buf:
                    break
                data = pending + buf
                aligned = (len(data) // 16) * 16
                if aligned > 0:
                    plain = _aes_ecb_decrypt(data[:aligned], key)
                    if held_plain:
                        out.write(held_plain)
                    # hold last block for PKCS7 unpad
                    held_plain = plain[-16:]
                    if len(plain) > 16:
                        out.write(plain[:-16])
                pending = data[aligned:]
                downloaded += len(buf)
                if total > 0:
                    pct = downloaded * 100 // total
                    mb = downloaded / (1024 * 1024)
                    total_mb = total / (1024 * 1024)
                    print(f"\r    ▪ Downloading: {mb:,.1f} MB / {total_mb:,.1f} MB ({pct}%)", end="", file=sys.stderr, flush=True)
            print("", file=sys.stderr)

        if pending:
            # try to handle non-aligned tail (shouldn't happen)
            raise RuntimeError("Incomplete/corrupted firmware stream (unaligned tail).")
        if held_plain:
            pad = held_plain[-1]
            if 1 <= pad <= 16 and held_plain[-pad:] == bytes([pad]) * pad:
                usable = held_plain[:-pad]
            else:
                usable = held_plain
            if usable:
                with open(tmp_path, "ab") as out:
                    out.write(usable)

        os.replace(tmp_path, out_path)

        final_size = os.path.getsize(out_path)
        if final_size < 1024 * 1024:
            raise RuntimeError(f"Downloaded file too small ({final_size} bytes), likely invalid.")


def resolve_latest_version(model: str, region: str, pda_hint: str = "") -> Optional[str]:
    url = f"https://fota-cloud-dn.ospserver.net/firmware/{region}/{model}/version.xml"
    req = urllib.request.Request(url, headers={"User-Agent": "Dalvik/2.1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            xml = resp.read().decode("utf-8", errors="replace")
    except Exception:
        return None

    # Collect all version strings from <latest ...>...</latest> and <upgrade ...> etc.
    candidates: list[str] = []
    for m in re.finditer(r"<(?:latest|upgrade)[^>]*>([^<]+)</(?:latest|upgrade)>", xml):
        v = m.group(1).strip()
        if v and v not in candidates:
            candidates.append(v)

    if not candidates:
        # fallback: any 4-part-ish version string
        for m in re.finditer(r">([A-Z0-9]+/[A-Z0-9]+/[A-Z0-9]+/[A-Z0-9]+)<", xml):
            v = m.group(1).strip()
            if v not in candidates:
                candidates.append(v)

    if not candidates:
        return None

    hint = (pda_hint or "").strip()
    if hint:
        # If hint is already a full version, return it
        if "/" in hint:
            return hint
        # Match by PDA prefix
        for v in candidates:
            parts = v.split("/")
            if parts and parts[0] == hint:
                return v
        # No exact match in XML; construct a plausible 4-part version (PDA/CSC/MODEM/PDA)
        # Use latest's CSC/MODEM if available.
        latest_parts = candidates[0].split("/")
        if len(latest_parts) >= 4:
            csc = latest_parts[1]
            modem = latest_parts[2]
            return f"{hint}/{csc}/{modem}/{hint}"
        return hint

    return candidates[0]


def main() -> int:
    ap = argparse.ArgumentParser(description="Download Samsung firmware via FUS (Malu Bifrost method)")
    ap.add_argument("--model", required=True)
    ap.add_argument("--region", required=True)
    ap.add_argument("--version", default="", help="Firmware version (PDA/CSC/Modem/PDA). If omitted, resolves latest.")
    ap.add_argument("-o", "--out", default="firmware.zip")
    args = ap.parse_args()

    version = args.version.strip()
    if not version or "/" not in version:
        hint = version
        print(f"    ▪ Resolving firmware version for {args.model} ({args.region}) {('(PDA ' + hint + ')') if hint else ''}...", file=sys.stderr)
        resolved = resolve_latest_version(args.model, args.region, pda_hint=hint)
        if not resolved:
            print("ERROR: Could not resolve firmware version.", file=sys.stderr)
            return 2
        version = resolved
        print(f"    ▪ Resolved version: {version}", file=sys.stderr)

    # FUS expects 4-part version for logic check; but binary inform needs full version string.
    # The version.xml gives full version like PDA/CSC/MODEM/PDA - use as-is.
    print(f"    ▪ FUS: connecting for {args.model} ({args.region}) version {version}", file=sys.stderr)

    client = FusClient()
    client.generate_nonce()
    info = client.binary_inform(args.model, args.region, version)
    print(f"    ▪ FUS: file={info['file_name']} size={info['size']} version={info['version']}", file=sys.stderr)
    client.binary_init(info)
    print(f"    ▪ FUS: downloading and decrypting...", file=sys.stderr)
    client.download(info, args.out)
    print(f"    ▪ FUS: saved to {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        raise SystemExit(130)
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        raise SystemExit(1)
