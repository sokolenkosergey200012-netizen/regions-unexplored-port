#!/bin/bash
# Prints class names and public signatures needed for porting (no code bodies).
./gradlew dumpClasspath -q --no-configuration-cache >/dev/null
CPF=$(find . -name classpath.txt -path '*build*' | head -1)
CP=$(paste -sd: "$CPF")
if grep -qx LIST tools/probe.txt; then
  while read -r j; do
    case "$j" in *minecraft*|*lithostitched*|*apollib*|*fabric*) [ -f "$j" ] && unzip -Z1 "$j" | grep '\.class$' | grep -v '\$' | sed 's/\.class$//;s/^/CLASS /';; esac
  done < "$CPF" | sort -u
fi
grep -v -x LIST tools/probe.txt | grep . | while read -r c; do echo "### $c"; javap -p -cp "$CP" "$c" 2>&1; done
