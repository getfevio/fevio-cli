# fevio-cli

Look up companies from the command line with the Fevio API.

```sh
pip install fevio-cli
export FEVIO_API_KEY=hf_...        # Account > API keys on any Fevio site

fevio company 00445790             # Tesco PLC, UK
fevio company 1590082 --site ro    # OMV Petrom, Romania
fevio company ro:1590082 --site co # same company through fevio.co
fevio search "greggs" --per-page 5
```

Output is the API's JSON answer (`cost`, `credits`, `data`), so it pipes into `jq`. Exit codes: 0 ok, 1 API error, 2 no key.

`--site` is `uk` (default, fevio.co.uk), `ro` (fevio.ro) or `co` (fevio.co). Each call spends credits like the API does; see the docs of each site for prices.

Built on the `fevio` Python package. For more endpoints, use that package directly.

## Tests

```sh
pip install -e ".[test]" && pytest
```

Tests use a mocked transport and never call the API.

## Licence

MIT
