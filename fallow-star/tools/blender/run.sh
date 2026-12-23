#!/bin/bash
# quiet runner: ./run.sh script.py args
/tmp/claude-0/s/694743953794/scratchpad/bl/bin/python "$@" 2>&1 | grep -E 'RENDER|EXPORT|BAKED|  LM|  VC|  unwrap|AO |Error|error|Traceback|File|line|assert' | tail -${T:-30}
