#!/bin/bash
# Validate the conference YAML files in docs/_data against their schemas:
# all of them, or only the files given as arguments (pre-commit passes the
# changed files). A changed schema checks every file.
set -e
status=0

cd "$(dirname "$0")/../.."

# Conferences from before this year keep the config they were written with,
# and are checked against schema-config-legacy.yaml. The current schema only
# describes configs from this year on, so it can require more of them.
legacy_before=2026

files=("$@")
if [[ ${#files[@]} -eq 0 || " ${files[*]} " == *"schema-"* ]]; then
    files=(docs/_data/*-config.yaml docs/_data/config-*.yaml
           docs/_data/*-schedule.yaml docs/_data/*-sessions.yaml)
fi

for file in "${files[@]}"; do
    name=$(basename "$file")
    case $name in
        schema-*) continue ;;
        *-schedule.yaml) schema=schema-schedule.yaml ;;
        *-sessions.yaml) schema=schema-sessions.yaml ;;
        *)
            year=$(echo "$name" | grep -oE '[0-9]{4}')
            if [[ $year -lt $legacy_before ]]; then
                schema=schema-config-legacy.yaml
            else
                schema=schema-config.yaml
            fi ;;
    esac
    yamale -s "docs/_data/$schema" "$file" -p ruamel || status=1
done
exit $status
