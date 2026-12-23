#!/usr/bin/env bash
# Runs the tests this workflow run was started for, with their evidence on:
#   TICKET              one ticket's folder (its own tests)
#   TICKETS + CASE_IDS  chosen tests of several tickets: old tests that a new ticket may have broken
#   none of them        every ticket's tests
#
# One pytest per ticket folder: two tickets may have files with the same name, and one pytest
# cannot load both. The evidence is set here, so a test cannot turn it off in its own file.
set -uo pipefail

KEY='^[A-Za-z][A-Za-z0-9_]*-[0-9]+$'
IDS='^[0-9]+(,[0-9]+)*$'
NO_TESTS=5 # pytest's exit code when it selected no test

ticket="${TICKET:-}" tickets="${TICKETS:-}" case_ids="${CASE_IDS:-}"
only=()
if [ -n "$ticket" ]; then
  folders=("$ticket")
elif [ -n "$tickets" ]; then
  if ! [[ "$case_ids" =~ $IDS ]]; then echo "CASE_IDS must be numbers separated by commas."; exit 2; fi
  read -r -a folders <<<"$tickets"
  only=(--allure-ids "$case_ids")
else
  folders=()
  for path in tests/*/; do [ -d "$path" ] && folders+=("$(basename "$path")"); done
fi

status=0 ran=0
for folder in ${folders[@]+"${folders[@]}"}; do
  if ! [[ "$folder" =~ $KEY ]]; then echo "Not a ticket key: $folder"; exit 2; fi
  if [ ! -d "tests/$folder" ]; then echo "No tests for $folder."; continue; fi
  python -m pytest "tests/$folder" ${only[@]+"${only[@]}"} --alluredir "$ALLURE_RESULTS" \
    --video on --tracing on --screenshot on
  code=$?
  if [ "$code" -eq "$NO_TESTS" ]; then echo "No test selected in $folder."; continue; fi
  ran=$((ran + 1))
  if [ "$code" -ne 0 ]; then status=$code; fi
done
if [ "$ran" -eq 0 ]; then echo "No test was run."; exit "$NO_TESTS"; fi
exit "$status"
