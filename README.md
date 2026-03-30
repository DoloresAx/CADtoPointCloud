### stl file example စမ်းရန် အောက်က link မှာ သွားယူပါ။

- [https://grabcad.com/library/l-metal-bracket-1](https://grabcad.com/library/l-metal-bracket-1)
- [https://grabcad.com/library/stool-mustafa-zorlu-1](https://grabcad.com/library/stool-mustafa-zorlu-1)
- [https://grabcad.com/library/p80-g19-1](https://grabcad.com/library/p80-g19-1)
- [https://grabcad.com/library/g45-1](https://grabcad.com/library/g45-1)
- [https://grabcad.com/library/propeller-2-blade-2](https://grabcad.com/library/propeller-2-blade-2)
- [https://grabcad.com/library/xk-450-vtol-drone-1](https://grabcad.com/library/xk-450-vtol-drone-1)


# Setup


### 1. Execution policy fix (virtual env ဆောက်ရန်)
```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```


### 2. Virtual environment ဆောက်တာ (folder နာမည်ကို .venv လို့ ပေးလေ့ရှိတယ်)
```bash
python -m venv .venv
```


### 3. အဲ့ဒီနောက် environment ကို Activate လုပ်ရပါမယ်။

Windows (PowerShell):

```powershell
.\.venv\Scripts\activate
```

or CMD:

```cmd
.\.venv\Scripts\activate.bat
```

Linux / Mac:

```bash
source .venv/bin/activate
```


### 4. install library
```bash
pip install open3d numpy
```


##### Possible error on Windows

Open3D ကို install လုပ်တဲ့အခါ path ရှည်လို့ Windows Long Path limit ကိုကျော်နေရင် အောက်က error ဖြစ်နိုင်တယ်။

> This system does not have Windows Long Path support enabled


##### Solution 1 – Enable Long Path on Windows

1. Start Menu မှာ `gpedit.msc` ရိုက် **Local Group Policy Editor** ကိုဖွင့်  
2. `Computer Configuration → Administrative Templates → System → Filesystem`  
3. ညာဘက် `Enable Win32 long paths` ကို double‑click လုပ်ပြီး `Enabled` ရွေး `Apply` / `OK` ကိုနှိပ်  
4. PC ကို restart လုပ်။  
5. `.venv` folder ကို ဖျက်ပြီး၊ project folder ထဲကနေ အောက်က command နဲ့ env အသစ်ပြန်ဆောက်။

```bash
python -m venv .venv
```

6. ပြီးမှ အောက်က command နဲ့ install ပြန်လုပ်။

```bash
pip install open3d numpy
```


##### Solution 2 – Shorten project path

- program file path ရှည်နေတာကို တိုအောင်ပြောင်းပေး (ဥပမာ `C:\proj\my_project` လိုမျိုး)။  
- ပြီးမှ env အသစ်ဆောက် install ပြန်လုပ်။


#### delete .venv
```bash
rm -rf .venv
```

Window CMD:

```cmd
rmdir /s /q .venv
```


#### check current env
```bash
echo %VIRTUAL_ENV%
```
```bash
python -c "import sys; print(sys.prefix != sys.base_prefix)"—True
```


### 5. Run
```bash
python cad_to_pointcloud.py
```