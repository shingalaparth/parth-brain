# Best sellers and prices from Shopify (read only)

Load the connector's `admin-graphql` skill and its `references/analytics.md` before the first query.

## Best sellers
```
{ y: shopifyqlQuery(query: "FROM sales SHOW net_items_sold, orders GROUP BY product_title, product_id SINCE -364d UNTIL today ORDER BY net_items_sold DESC LIMIT 20") { parseErrors tableData { columns { name } rows } } }
```
- Use 12 months. On a small store 90 days has too few orders to rank; a few bulk orders jump to the top. Show the order count beside units.
- Filter to the category asked (curtains: leave out blinds and rugs).

## Prices and status of those products
```
{ top: nodes(ids: ["gid://shopify/Product/ID1", "gid://shopify/Product/ID2"]) { ... on Product { title status totalInventory handle variants(first: 40) { nodes { title price availableForSale } pageInfo { hasNextPage } } } } }
```
## Lowest prices in the store
```
{ products(first: 40, query: "status:active price:<=429") { nodes { title priceRangeV2 { minVariantPrice { amount } } variants(first: 12) { nodes { title price availableForSale } } } } }
```
Raise or lower the number until the floor shows. Check the variant that gives the low price: one odd cheap size is a mistake to report, not a price to advertise.

## Is this curtain ours?
`{ products(first: 20, query: "title:Tree*") { nodes { title status featuredMedia { preview { image { url(transform: {maxWidth: 240}) } } } } } }` shows drafts too: DRAFT means nobody can buy it. To match a picture, put the ad's crop beside store photos (`scripts/sheet.py`) and compare the print at a large size; thumbnails mislead.

## Without the connector
`https://<store>/products.json?limit=250&page=N` and `/search/suggest.json?q=<words>&resources[type]=product`, `/products/<handle>.js` for each size. Ask slowly: the store answers 429. Use a generic User-Agent.

## Privacy
Sales numbers are the client's. They stay in the brain and the chat: never on an ad or outside.
