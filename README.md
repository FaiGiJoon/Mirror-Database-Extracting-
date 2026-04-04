# Mirror Database Extractor

This repository converts package description files from a mirror repository into JSON format.

## Setup

Generate JSON files from `.desc` files:

```bash
find ./repo/ -type f -name '*.desc' -print0 | parallel -0 python desc.py
```
