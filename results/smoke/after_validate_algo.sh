#!/bin/bash
S=~/work/results/smoke; source ~/work/env.sh
until [ -f $S/05c-validate-algorand-sdk.done ]; do sleep 10; done
$S/step.sh 05e-evaluate-algorand-3 req2test evaluate --predictions $S/codex-plus-algo/predictions.jsonl --project algorand-sdk --instances $S/ids-algorand-sdk-3.txt --run-id smoke-codexplus-algo-3 --workers 3 --metrics all
req2test report --run-id smoke-codexplus-algo-3 > $S/05f-report-algorand-3.txt 2>&1
touch $S/05f.done
