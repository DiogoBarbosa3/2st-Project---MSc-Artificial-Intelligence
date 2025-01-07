import React from 'react';
import {Store} from "./types/Store";
import './StoreSelector.css'

interface StoreSelectorProps {
  stores: Store[];
  onSelect: (storeId: number) => void;
}

const StoreSelector: React.FC<StoreSelectorProps> = ({ stores, onSelect }) => {
  return (
    <select onChange={(e) => onSelect(Number(e.target.value))}>
      {stores.map((store) => (
        <option key={store.storeId} value={store.storeId}>
          {store.storeName}
        </option>
      ))}
    </select>
  );
};

export default StoreSelector;