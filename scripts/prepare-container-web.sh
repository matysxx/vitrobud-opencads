#!/bin/sh
# Prepare only generated Trunk output for the private Caddy runtime.
set -eu

bundle=${1:?usage: prepare-container-web.sh DIST_DIRECTORY}
index="$bundle/index.html"
test -f "$index" || { echo "Missing generated index.html" >&2; exit 1; }
command -v gzip >/dev/null || { echo "gzip is required" >&2; exit 1; }

# Trunk 0.21.14 emits this main-WASM preload in addition to the initializer's
# own fetch. Fail closed if its output shape changes in a future upgrade.
pattern='<link rel="preload" href="/OpenCADStudio-[[:alnum:]_-]+_bg[.]wasm" crossorigin="anonymous" integrity="sha384-[^"]+" as="fetch" type="application/wasm">'
# Trunk can concatenate multiple tags on one line. Count tags, not lines, and
# preserve neighboring modulepreload tags and the rest of the generated HTML.
all_preloads=$(grep -oE '<link[^>]*rel="preload"[^>]*type="application/wasm"[^>]*>' "$index" | wc -l | tr -d ' ')
matching=$(grep -oE "$pattern" "$index" | wc -l | tr -d ' ')
if [ "$all_preloads" -ne 1 ] || [ "$matching" -ne 1 ]; then
    echo "Expected exactly one recognized Trunk main-WASM preload" >&2
    exit 1
fi

wasm_name=$(grep -oE "$pattern" "$index" | sed -E 's#.*href="/([^"]+)".*#\1#')
test -f "$bundle/$wasm_name" || { echo "Missing main WASM: $wasm_name" >&2; exit 1; }

index_tmp=$(mktemp "$bundle/.index.XXXXXX")
trap 'rm -f "$index_tmp"' EXIT HUP INT TERM
sed -E "s#${pattern}##" "$index" > "$index_tmp"
mv "$index_tmp" "$index"
trap - EXIT HUP INT TERM

# Keep the originals for clients without gzip support. -n removes source
# filename/timestamp so the sidecars and worker cache stamp are reproducible.
find "$bundle" -type f -name '*.wasm' -exec sh -ec '
    for wasm do
        tmp=$(mktemp "$wasm.gz.XXXXXX")
        trap '\''rm -f "$tmp"'\'' EXIT HUP INT TERM
        gzip -n -6 -c "$wasm" > "$tmp"
        gzip -t "$tmp"
        mv "$tmp" "$wasm.gz"
        trap - EXIT HUP INT TERM
    done
' sh {} +
