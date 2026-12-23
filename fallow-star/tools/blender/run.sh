#!/bin/bash
# quiet runner: ./run.sh script.py args   (set PY to a Python that has the bpy module)
"${PY:-python3}" "$@" 2>&1 | grep -E 'RENDER|EXPORT|BAKED|  LM|  VC|  unwrap|AO |Error|error|Traceback|File|line|assert' | tail -${T:-30}
