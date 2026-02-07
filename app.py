from flask import Flask, render_template
import psutil
import shutil

app = Flask(__name__)

@app.route("/")
def index():
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    disk = shutil.disk_usage("/").used / shutil.disk_usage("/").total * 100
    temp = psutil.sensors_temperatures()["cpu_thermal"][0].current

    return render_template(
        "index.html",
        cpu=round(cpu, 1),
        mem=round(mem, 1),
        disk=round(disk, 1),
        temp=round(temp, 1)
    )

app.run(host="0.0.0.0", port=5000)
