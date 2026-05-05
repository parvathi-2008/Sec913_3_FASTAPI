import { useState } from 'react'
import axios from 'axios'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import heroImg from './assets/hero.png'
import './App.css'

function App() {
  const [products, setProducts] = useState([])

  const [UserStatus, setUserStatus] = useState(0)
  const [UserRole, setUserRole] = useState(0)
  const [UserPendingTask, setUserPendingTask] = useState(0)

  // Change credentials if needed
  const username = "staff"
  const password = "staff123"

  // 🔹 Fetch from your FastAPI
  const fetchProducts = async () => {
    try {
      const response = await axios.get("http://127.0.0.1:8000/products")
      setProducts(response.data)
    } catch (error) {
      console.error("Error fetching data:", error)
    }
  }

  // 🔹 Fetch from Dummy API
  const fetchProducts1 = async () => {
    try {
      const response = await axios.get("https://dummyjson.com/products")
      setProducts(response.data.products)
    } catch (error) {
      console.error("Error fetching data:", error)
    }
  }

  // 🔹 Login API (FIXED)
  const loginAndFetch = async () => {
    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/login",
        {
          username: username,
          password: password
        }
      )

      console.log("Login:", response.data)

      setUserPendingTask(response.data.UserPendingTask)
      setUserRole(response.data.UserRole)
      setUserStatus(response.data.UserStatus)

    } catch (error) {
      console.error("Error:", error)
    }
  }

  // 🔹 Add user
  const addUser = async () => {
    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/add_user",
        {
          username: "sec913",
          password: "sec913@123",
          role: 3,
          pending_task: 123
        }
      )

      console.log("Add User Response:", response.data)
      alert("User added successfully!")

    } catch (error) {
      console.error("Error:", error)

      if (error.response) {
        alert(error.response.data.detail)
      } else {
        alert("Something went wrong!")
      }
    }
  }

  return (
    <>
      <section id="center">
        <div className="hero">
          <img src={heroImg} className="base" width="170" height="179" alt="" />
          <img src={reactLogo} className="framework" alt="React logo" />
          <img src={viteLogo} className="vite" alt="Vite logo" />
        </div>

        <button onClick={fetchProducts}>My API Connect</button>
        <button onClick={fetchProducts1}>DummyJSON API Connect</button>
        <button onClick={loginAndFetch}>Login</button>
        <button onClick={addUser}>Register</button>

        <h3>User Profile</h3>
        <br />User Status : {UserStatus}
        <br />User Role : {UserRole}
        <br />User Task : {UserPendingTask}

        <ul>
          {products.map((p, index) => (
            <li key={index}>
              {p.name || p.title} - ₹{p.price}
            </li>
          ))}
        </ul>
      </section>
    </>
  )
}

export default App