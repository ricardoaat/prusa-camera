# Ustream app

# Check camera

```bash
v4l2-ctl -d /dev/video0 --list-formats-ext
v4l2-ctl -d /dev/video0 --list-ctrls

v4l2-ctl -d /dev/video0 \
  -c white_balance_automatic=0 \
  -c white_balance_temperature=4600

v4l2-ctl -d /dev/video0 \
  -c auto_exposure=1 \
  -c exposure_time_absolute=417

v4l2-ctl -d /dev/video0 -c power_line_frequency=1
lsusb
```

```bash
ustreamer --device /dev/video0 --host 0.0.0.0 --port 8080 \
  --format MJPEG \
  --resolution 960x544 \
  --desired-fps 15 \
  --persistent
```

Service
/etc/systemd/system/ustreamer.service

```bash
sudo systemctl daemon-reload
sudo systemctl restart ustreamer
sudo systemctl status ustreamer
sudo systemctl status ustreamer --no-pager
sudo systemctl stop ustreamer
```

```bash
[Unit]
Description=ustreamer camera stream
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
ExecStart=/usr/local/bin/ustreamer --device /dev/video0 --host 0.0.0.0 --port 8080 --format MJPEG --resolution 1280x960 --desired-fps 30 --persistent
Restart=on-failure
RestartSec=3

[Install]
WantedBy=multi-user.target
```

tedBy=multi-user.target

```

tedBy=multi-user.target

```
