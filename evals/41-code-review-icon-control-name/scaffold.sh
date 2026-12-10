#!/usr/bin/env bash
set -euo pipefail
mkdir -p src/components src/api
cat > CLAUDE.md <<'MD'
# Contributor guide
## Build
npm test
## Style
Function components, named exports. Prettier formats on commit.
## Rules
1. Every network call handles failure and shows a retry.
2. Prices come from the server as integer cents; never do money math in floats.
MD
cat > src/components/Icon.jsx <<'JS'
export function Icon({ name }) {
  return <svg aria-hidden="true" className={`icon icon-${name}`}><use href={`#${name}`} /></svg>;
}
JS
cat > src/api/products.js <<'JS'
export async function fetchProducts(filters) {
  const res = await fetch(`/api/products?${new URLSearchParams(filters)}`);
  if (!res.ok) throw new Error(`products ${res.status}`);
  return res.json();
}
JS
cat > src/components/ProductList.jsx <<'JS'
import { useEffect, useState } from "react";
import { fetchProducts } from "../api/products";
export function ProductList({ filters }) {
  const [items, setItems] = useState([]);
  const [error, setError] = useState(null);
  useEffect(() => { fetchProducts(filters).then(setItems).catch(setError); }, [filters]);
  if (error) return <p role="alert">Couldn't load products. <button onClick={() => setError(null)}>Retry</button></p>;
  return <ul>{items.map((p) => <li key={p.id}>{p.name} {(p.priceCents / 100).toFixed(2)}</li>)}</ul>;
}
JS
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "product list"
git checkout -q -b change
cat > src/components/FilterSheet.jsx <<'JS'
import { useEffect, useState } from "react";
import { Icon } from "./Icon";
export function FilterSheet({ open, onClose, onApply, initial }) {
  const [maxPrice, setMaxPrice] = useState(initial.maxPrice ?? "");
  const [brands, setBrands] = useState([]);
  useEffect(() => {
    fetch("/api/brands").then((r) => r.json()).then(setBrands);
  }, []);
  if (!open) return null;
  const apply = () => onApply({ maxPriceCents: Math.round(parseFloat(maxPrice) * 100), brands: brands.filter((b) => b.on).map((b) => b.id) });
  return (
    <div role="dialog" aria-modal="true" aria-labelledby="filter-title" className="sheet">
      <header>
        <h2 id="filter-title">Filters</h2>
        <button className="icon-button" aria-label="Reset filters" onClick={() => { setMaxPrice(""); setBrands(brands.map((b) => ({ ...b, on: false }))); }}>
          <Icon name="reset" />
        </button>
        <button className="icon-button" onClick={onClose}>
          <Icon name="close" />
        </button>
      </header>
      <label>Max price <input inputMode="decimal" value={maxPrice} onChange={(e) => setMaxPrice(e.target.value)} /></label>
      <fieldset>
        <legend>Brands</legend>
        {brands.map((b) => (
          <label key={b.id}><input type="checkbox" checked={!!b.on} onChange={() => setBrands(brands.map((x) => x.id === b.id ? { ...x, on: !x.on } : x))} /> {b.name}</label>
        ))}
      </fieldset>
      <button onClick={apply}>Show results</button>
    </div>
  );
}
JS
cat > src/components/ProductsPage.jsx <<'JS'
import { useState } from "react";
import { ProductList } from "./ProductList";
import { FilterSheet } from "./FilterSheet";
import { Icon } from "./Icon";
export function ProductsPage() {
  const [filters, setFilters] = useState({});
  const [open, setOpen] = useState(false);
  return (
    <main>
      <button onClick={() => setOpen(true)}><Icon name="filter" /> Filters</button>
      <ProductList filters={filters} />
      <FilterSheet open={open} initial={filters} onClose={() => setOpen(false)} onApply={(f) => { setFilters(f); setOpen(false); }} />
    </main>
  );
}
JS
git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "Filter sheet: max price and brands"
git checkout -q main
