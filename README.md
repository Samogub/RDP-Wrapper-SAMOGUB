<p align="center">
  <img src="preview.png" alt="RDP Wrapper - SAMOGUB version" width="820">
</p>

<h1 align="center">RDP Wrapper — SAMOGUB version</h1>

<p align="center">A second Windows session <b>made for AD-Bot</b> — 1920×1080, clean Windows, the bot works there 110%.<br>
Keep using your PC meanwhile. Works on small monitors too (1440×900 etc).</p>

---

## ⬇️ Download

**[Download RDPWrap.zip](../../raw/main/RDPWrap.zip)**  (≈2.3 MB)

After download, check it is the real file:

```powershell
Get-FileHash .\RDPWrap.zip -Algorithm SHA256
```

It must equal:

```
B00368460D78206F0C2A8B742A7C3A993A6E0E755234FE4A8B985DCAB3012D7B
```

> Your antivirus may say **"HackTool: RDPWrap"**. That is normal — RDP Wrapper changes how Windows RDP works, it is **not** a virus. The app also checks its own files on start and warns you if anything was changed since release.

---

## 🚀 How to use

1. **Unpack** the zip. If the antivirus flags it, add the folder to exclusions.
2. Open **`RDP Wrapper SAMOGUB.bat`** → **Yes**. The **Start here** page shows the steps in order.
3. **1 Install** — once per PC. Turns on the useful bot settings by itself (keep session alive, no sleep, draw when minimised).
4. **2 Bot user** → **Create** → **Connect**. Inside: install Roblox, put the bot in `C:\ADBot`.
5. **3 Bot Windows** → **Prepare**, then sign the bot user out and in. One button makes Windows exactly the way the bot wants (scale 100 %, English keyboard, no pop-ups, no HDR, clean colours). **OCR check** installs English text recognition if missing.
6. Start the bot. **Minimise** the RDP window — closing it with ✕ stops Roblox drawing and the bot goes blind.

Full guide: **`README.txt`** inside the pack.

---

## ✨ What it does

- **App in the AD Bot style** — status tiles say what works and what to press.
- **Bot Windows in one button** — scale 100 %, English keyboard, no notifications / Game Bar / Sticky Keys, no screen saver, clean colours, no HDR or Night light. Undo in one click.
- **OCR check** — English text recognition for reading rewards and raid names.
- **Bot user** in one step, password never expires.
- **Keep bot session alive** and **PC never sleeps** — on from the first start.
- **Start AD Bot on login.**
- **Repair after a Windows update** — newest config, never an older one. Puts back `rdpwrap.dll` if the antivirus deleted it.
- **File check** — the app warns you if a pack file was changed since release.

---

## 🔒 Is it safe?

Yes. It only **unlocks** the Remote Desktop that Windows already has (multiple sessions), it installs nothing hidden. Passwords are typed in the app and are **never saved or logged**. Always download it **from this page** and check the SHA256 above — that is how you know nobody slipped their own code into a reposted copy.

---

## 🙏 Credits

- **RDP Wrapper** by Stas'M Corp. (stascorp)
- **rdpwrap.ini** config by sebaxakerhtc
- **Remote Desktop Plus** (rdp.exe) by donkz
- App, setup and this pack by **⎝⎝✧SAMOGUB✧⎠⎠**
