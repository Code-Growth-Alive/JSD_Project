// import React from 'react'
import axios from "axios";
import { useState } from "react";
import "./login.css";
import { useNavigate } from "react-router-dom";

function Login() {
  const [values, setValues] = useState({ email: "", password: "" });
  const [error, setError] = useState(null);
  const navigate = useNavigate();
  axios.defaults.withCredentials = true;
  const connexion = (event) => {
    event.preventDefault();
    axios
      .post("http://localhost:3000/auth/adminlogin", values)
      .then((result) => {
        console.log(result)
        if (result.data.loginStatus) {
          navigate("/dashboard");
        } else {
          setError(result.data.Error);
          setTimeout(() => {
            setError(null);
          }, 2000);
        }
      })
      .catch((err) => console.log(err));
  };
  return (
    <div className="body">
      <div className="container">
        {error && (
          <div className="alert" role="alert">
            <p>{error}</p>
          </div>
        )}
        <h1>Admin - Login</h1>
        <form method="post" onSubmit={connexion}>
          {/* onSubmit={connexion} */}
          <label htmlFor="email"></label>
          <input
            type="email"
            id="email"
            name="email"
            placeholder="Entrez votre adresse mail"
            autoComplete="off"
            onChange={(e) => setValues({ ...values, email: e.target.value })}
          />
          <label htmlFor="password"></label>
          <input
            type="password"
            id="password"
            name="password"
            placeholder="Entrez votre mot de passe"
            onChange={(e) => setValues({ ...values, password: e.target.value })}
          />
          <button type="submit">CONNEXION</button>
        </form>
      </div>
    </div>
  );
}

export default Login;
