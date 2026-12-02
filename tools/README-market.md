# Monthly market reports

1. Update `data/market.json` with the new MIBOR Market Insights numbers (Yearly-YTD, By City, Comparison chart; SFR + condo + townhouse; counties Hendricks, Johnson, Marion, Morgan; cities Camby, Greenwood, Martinsville, Monrovia, Mooresville, Plainfield).
   - `year` = the data year; `through_month` = last full month in the data; `p26/s26/d26/pl` = that year; `p25/s25/d25` = same months of the prior year (field names never change).
   - `updated` / `updated_iso` = today; `data_updated` = MIBOR's "updated" date.
2. From the repo root run `python3 tools/make_market.py`. It rewrites market.html and market-<town>.html.
