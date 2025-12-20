#!/bin/bash

service dbus start
/usr/sbin/xrdp-sesman
exec /usr/sbin/xrdp -nodaemon
