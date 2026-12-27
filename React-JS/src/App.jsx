import './App.css';
function Product(props) {
  return (
    <div>
      <h2>{props.name}</h2>
      <p>₹{props.price}</p>
    </div>
  );
}

function App() {
  return (
    <>
      <Product name="Laptop" price={65000} />
      <Product name="Mouse" price={500} />
      <Product name="Keyboard" price={200} />
    </>
  );
}

export default App;
