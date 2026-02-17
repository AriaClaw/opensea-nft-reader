# OpenSea NFT Reader

A simple Python utility for reading NFT data from the OpenSea API.

## Features

- Fetch NFT collection data
- Retrieve individual asset information
- Support for OpenSea API key (for higher rate limits)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### As a Module

```python
from opensea_reader import OpenSeaReader

reader = OpenSeaReader()
collection = reader.get_collection("cryptopunks")
print(collection)
```

### Command Line

```bash
python opensea_reader.py
```

## Configuration

Set your OpenSea API key for higher rate limits:

```python
reader = OpenSeaReader(api_key="your-api-key")
```

Get your API key at: https://docs.opensea.io/

## API Reference

### `get_collection(collection_slug)`
Fetch collection data by slug.

**Parameters:**
- `collection_slug` (str): OpenSea collection slug

**Returns:** dict with collection data

### `get_asset(contract_address, token_id)`
Fetch specific asset data.

**Parameters:**
- `contract_address` (str): NFT contract address
- `token_id` (str): Token ID

**Returns:** dict with asset data

## License

MIT
