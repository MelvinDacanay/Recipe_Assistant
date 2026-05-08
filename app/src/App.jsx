import { useState } from 'react';

function App() {
  const [ingredients, setIngredients] = useState('');
  const [food, setFood] = useState('');
  const [items, newItem] = useState('')
  const [itemlist, newList] = useState([])

  const callItems = async () => {
    const response = await fetch('http://localhost:8000/autocorrect',
    {method: 'POST',
    headers: {
        'content-type': 'application/json',
      },
    body: JSON.stringify(items)})
    const item = await response.json()
    newList(Object.values(item))
  }

  const newIngredient = async () => {
    const response = await fetch('http://localhost:8000/io'
      , {
        method: 'POST',
        headers: {
          'content-type': 'application/json',
        },
        body: JSON.stringify(ingredients),
      });
    const result = await response.json();
    setFood(result[0]);
  };




  return (
    <div style={{ 
      maxWidth: '500px', 
      margin: '40px auto', 
      padding: '20px', 
      borderRadius: '12px', 
      boxShadow: '0 4px 12px rgba(0,0,0,0.1)',
      fontFamily: 'system-ui, sans-serif',
      backgroundColor: '#fff'
    }}>
      <h1 style={{ fontSize: '1.5rem', marginBottom: '20px', color: '#333' }}>
        Recipe Assistant
      </h1>

      {/* Ingredient Input Section */}
      <div style={{ marginBottom: '30px' }}>
        <label style={{ display: 'block', fontWeight: '600', marginBottom: '8px' }}>
          Add Ingredients *leave a space between each entry
        </label>
        <div style={{ display: 'flex', gap: '10px' }}>
          <input
            type='text'
            placeholder="Enter ingredients (e.g. Tomato, Basil)"
            value={ingredients}
            onChange={(e) => setIngredients(e.target.value)}
            style={{ flex: 1, padding: '10px', borderRadius: '6px', border: '1px solid #ccc' }}
          />
          <button 
            onClick={newIngredient}
            style={{ padding: '10px 20px', backgroundColor: '#007bff', color: 'white', border: 'none', borderRadius: '6px', cursor: 'pointer', fontWeight: '500' }}
          >
            Add
          </button>
        </div>
        {food && (
          <div style={{ marginTop: '12px', padding: '10px', backgroundColor: '#f8f9fa', borderRadius: '6px', borderLeft: '4px solid #007bff' }}>
            <strong>Classification:</strong> {food}
          </div>
        )}
      </div>

      {/* Item Search Section */}
      <div>
        <label style={{ display: 'block', fontWeight: '600', marginBottom: '8px' }}>
          Search Items
        </label>
        <div style={{ display: 'flex', gap: '10px', marginBottom: '20px' }}>
          <input
            type='text'
            placeholder="Search items..."
            onChange={(e) => newItem(e.target.value)}
            style={{ flex: 1, padding: '10px', borderRadius: '6px', border: '1px solid #ccc' }}
          />
          <button 
            onClick={callItems}
            style={{ padding: '10px 20px', backgroundColor: '#28a745', color: 'white', border: 'none', borderRadius: '6px', cursor: 'pointer', fontWeight: '500' }}
          >
            Search
          </button>
        </div>

        <ul style={{ listStyle: 'none', padding: 0 }}>
          {itemlist.length > 0 ? (
            itemlist.map((item, index) => (
              <li key={index} style={{ 
                padding: '10px', 
                borderBottom: '1px solid #eee',
                display: 'flex',
                alignItems: 'center'
              }}>
                • {item}
              </li>
            ))
          ) : (
            <li style={{ color: '#888', fontStyle: 'italic' }}>No items found.</li>
          )}
        </ul>
      </div>
    </div>
  );
}

export default App
