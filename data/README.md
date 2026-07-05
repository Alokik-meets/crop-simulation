# Data Directory

- `sample_field.json` — Example field/crop definition (soil properties, crop metadata).
- `weather/` — Historical or sample weather data files (CSV) used when
  `WeatherModel` is configured with `source: "csv"` in
  `config/default_config.yaml`. Each CSV should contain columns:
  `date, temperature_c, precipitation_mm, reference_et_mm, solar_radiation_mj`.
