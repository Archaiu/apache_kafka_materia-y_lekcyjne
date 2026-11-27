# Demo Apache Kafka — `light` & `dark`

1. Zainstaluj bibliotekę Pythona:
   ```bash
   pip install -r requirements.txt
   ```

2. W konsoli kontenera Kafki uruchom komendy z `kafka_commands.sh` (utworzenie topików `light` i `dark` z 3 partycjami).

3. W pierwszym terminalu uruchom 10 serwisów:
   ```bash
   python3 run_services.py
   ```

4. W drugim terminalu wyślij 100 kolorów:
   ```bash
   python3 send_colors.py
   ```

5. Wyniki zapisują się na bieżąco do `outputs.txt`.
