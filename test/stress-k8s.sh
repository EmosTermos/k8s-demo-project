#!/usr/bin/env bash

kubectl run loadgen --rm -it --image=busybox -- /bin/sh
while true; do wget -q -O- http://api:8000/items/1?slow_ms=50; done

kubectl get pods -n k8s-demo -w