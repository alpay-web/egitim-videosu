import subprocess, datetime
print("CPU test çalıştı", datetime.datetime.utcnow())
print(subprocess.run("nproc; free -g; nvidia-smi -L", shell=True, capture_output=True, text=True).stdout)
open("/kaggle/working/ok.txt","w").write("ok")
# gpu
