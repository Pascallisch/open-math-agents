# Thing 2 signed replay bundle, 2026-12-06. Run in an empty scratch directory.
import base64,gzip,json,pathlib

PAYLOAD = """
H4sIAAAAAAACA+3dXW/iRhQG4P/i66XyvMd85a5qu1IvKkWb9qr0wguTDQ3ByDa7raL89xoW2GADns6xGjp6o
70gg4eQJY/mnJnxnOfofr6wRXTzHOXp8tFI78HOPz2UJn791TPVv+oL1QPTgzG9uBd/N8uWNrqJ4skyevfve2
frsur8PInSSXRj4neTaFU9mETbKydR9f1i+4SpHq2rR1W/TVv11M3m4vX+wTKb2WJzJQw2L5LPn+xdaVe7tm2
ntCh3V6/SeX6bFfNyni2LV20/L0v7KU8X+6Y8m62n5W1u7+d/2eK49VdblPump+rp2e3l9tqr3Gf5lzQ/1en4
mYvdau83t59tXlQ/sfar7dtrlz+tF+X8h3Sx2Fw3Hsm+6aenVfn3tgn7pvfptMzyO1uWCzt73X33RorXbb8tc
1tki8/HV36wf9ppaWd302xlD29sZdPy+7K01Y8sjhp/nBertJw+HF7ka3Pt5+0asy82//r6x0+8r365j+n08b
j1g51m1X/I4ZU3n/wvafFY/5x3zfs3vmueptWbOnwa6+Wm/fc/Xlz//EWFR5zxiAeeuC4nJpsWNnEdTUwyHZO
B0ZCp9b5ABobjzX843oyb482Y403neFTBGpyDNfgEa8m4X7eTjBPSaaGD/rhOB/0R6XRMR1TjjjiPO2IYqjFU
C4HM5o/dn0y993ky1RU+oZoZDhuhmhkOCKcFTvVh9et2qjYhn675QMUHzny8grVBY8xJtoEI8VwM1gaDRrA26
JNOx3RUkwRwniSA1yQB6fjR+Tb/fKAzMqTTLR1RBW3iHLSJYZ7DPCcEMtXfrIJMo/dZMpsrffKcpJHlCNEQzZ
ujgQoNnNGAaIgmEDRQjTRwHmnAkYZoAkGjmoaG8zQ0wPCMaAJBI6qcRpxzGjGcBiCZEMhssnN/Ms3e58hsr/Q
ZZ0iGZK6PDFRk4EwGJEMyQZCBapSB8ygDjjIkEwQZqAIzOAdmYGBGMkGQUS1pwnlJE2AuQzJBkBFV+i/O6b8Y
zpiRTABkoDo7AK1nB0B9dgDJkMz1kfFO/9F6+zPUtz+TDMlcHRn/9B+tt6FBfRsayZDMtZFRpP9o3dEM9Y5mk
iGZKyOjWf1H6+o/1Kv/JEMyV0UmUZFJWskkJEMyQZEZbSMrz/MCT3U+AjM6isqEG5kpJgwxvieenep8Xgx4kx
nFBCLG96CzU53PixHeLEMxYYjxPqjpVOezYsAbmSkmFDFQjDEXj2c6EsO7mCkmEDHexzKd6nxWjPAWZooJQ4w
YRVQmxjEqEx4vQzHBiFFEZWIcozLh2TIUE4oYKKIygWNUJjxYhmICEZMYhZjEOIpJuOJPLyF4gVGs+MM4rvjD
sz5gEjfrNcWs19R6jrlplgD41kQ33bjxX/eHcVz3h2+dsz6a5/+zRKCXG5bO6NiN/+o/jOPqPzyLnHG88XOTN
OtmJCyt2a0bxR4AGMc9APAt1UQ3Xm7QdAPWm+nYDRTjjeNOAPjWaaKbzsYbuunWjWI/AIzjfgB4FmmiGz83w1
HDzZB1nDt1A8WuAMBxVwA8i86M62pGNMP55zf2oojP4LgnAJ71ZuiFXq7Ni2JHAOC4IwCepWbohV6uzIso9gN
AHPcDwLPKDL3Qy3V5EaPIX8Q45i/iWy8DzS1n4J6zNjPN6TKuznStxj+LEeOYxYhvyQyq8VLTmCxLOFfWrRpF
LiPGMZcR36oZVOOjZtAI0AaM0DpVA0VGI3DMaMTz5MzGvjPuOmNG86ZeEqPwkhhHLwnPAKSX/4WXl5d/AAfSo
zl9owAA
"""

if __name__ == "__main__":
    contents=json.loads(gzip.decompress(base64.b64decode(PAYLOAD)))
    for name,text in contents["files"].items():
        if pathlib.Path(name).name != name:
            raise ValueError(name)
        with open(name,"x",encoding="utf-8") as f:
            f.write(text)
    print("Extracted",len(contents["files"]),"Thing 2 replay files.")
