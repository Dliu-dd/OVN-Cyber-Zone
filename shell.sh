#!/bin/bash

if [ $# -ne 1 ]; then
    echo "Usage: $0 <container name>"
    exit 1
fi

exec docker exec -it "$1" bash
