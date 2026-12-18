#!/usr/bin/env bash
# Escolhe a cena conforme o tempo atual em Barbacena (Open-Meteo, sem chave)
# e copia para dist/scene.svg.
set -euo pipefail
cd "$(dirname "$0")"
url='https://api.open-meteo.com/v1/forecast?latitude=-21.2258&longitude=-43.7736&current=weather_code,is_day&timezone=America%2FSao_Paulo'
json=$(curl -fsS --retry 3 --max-time 20 "$url")
code=$(jq -r '.current.weather_code' <<<"$json")
day=$(jq -r '.current.is_day' <<<"$json")
if [ "$day" = 0 ]; then
  scene=noite
else
  case "$code" in
    0|1) scene=sol ;;
    2|3|45|48) scene=nublado ;;
    *) scene=chuva ;;   # garoa, chuva, neve e trovoada
  esac
fi
echo "código $code, dia $day: $scene"
mkdir -p ../dist
cp "scene-$scene.svg" ../dist/scene.svg
