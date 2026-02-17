#!/usr/bin/env python3
"""
Simple OpenSea NFT Data Reader
Fetches and displays NFT collection data from OpenSea API
"""

import requests
import json
from typing import Optional, Dict, Any


class OpenSeaReader:
    """Reads NFT data from OpenSea"""
    
    BASE_URL = "https://api.opensea.io/api/v1"
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize with optional API key for higher rate limits"""
        self.api_key = api_key
        self.headers = {}
        if api_key:
            self.headers["X-API-KEY"] = api_key
    
    def get_collection(self, collection_slug: str) -> Dict[str, Any]:
        """
        Fetch collection data from OpenSea
        
        Args:
            collection_slug: OpenSea collection slug (e.g., 'cryptopunks')
        
        Returns:
            Collection data as dict
        """
        url = f"{self.BASE_URL}/collection/{collection_slug}"
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching collection: {e}")
            return {}
    
    def get_asset(self, contract_address: str, token_id: str) -> Dict[str, Any]:
        """
        Fetch asset data from OpenSea
        
        Args:
            contract_address: NFT contract address
            token_id: Token ID of the NFT
        
        Returns:
            Asset data as dict
        """
        url = f"{self.BASE_URL}/asset/{contract_address}/{token_id}"
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching asset: {e}")
            return {}


def main():
    """Demo: Fetch and display a collection"""
    reader = OpenSeaReader()
    
    # Example: Fetch CryptoPunks collection data
    print("Fetching CryptoPunks collection data...")
    collection = reader.get_collection("cryptopunks")
    
    if collection:
        print("\n=== Collection Info ===")
        print(f"Name: {collection.get('collection', {}).get('name')}")
        print(f"Description: {collection.get('collection', {}).get('description', 'N/A')[:100]}...")
        print(f"Floor Price: {collection.get('collection', {}).get('stats', {}).get('floor_price')} ETH")
        print(f"Total Supply: {collection.get('collection', {}).get('stats', {}).get('total_supply')}")
    else:
        print("Failed to fetch collection data")


if __name__ == "__main__":
    main()
