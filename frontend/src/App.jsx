import { useEffect, useMemo, useState } from 'react'
import axios from 'axios'
import './App.css'

const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'
const tokenStorageKey = 'todo_app_token'

function App() {
  const [view, setView] = useState('login')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)
  const [authToken, setAuthToken] = useState(() => localStorage.getItem(tokenStorageKey) || '')

  const [loginForm, setLoginForm] = useState({ identifier: '', password: '' })
  const [registerForm, setRegisterForm] = useState({ username: '', email: '', password: '' })
  const [todos, setTodos] = useState([])
  const [newTodoTitle, setNewTodoTitle] = useState('')

  const authHeaders = useMemo(
    () => ({ Authorization: authToken ? `Bearer ${authToken}` : '' }),
    [authToken]
  )

  useEffect(() => {
    if (authToken) {
      fetchTodos()
    }
  }, [authToken])

  const handleError = (message) => {
    setError(message)
    setTimeout(() => setError(''), 4000)
  }

  const fetchTodos = async () => {
    setLoading(true)
    try {
      const response = await axios.get(`${API_URL}/todos/`, { headers: authHeaders })
      setTodos(response.data || [])
    } catch (err) {
      handleError('Failed to load todos. Check your login.')
      setAuthToken('')
      localStorage.removeItem(tokenStorageKey)
    } finally {
      setLoading(false)
    }
  }

  const handleLogin = async (event) => {
    event.preventDefault()
    setLoading(true)
    try {
      const payload = new URLSearchParams()
      payload.append('username', loginForm.identifier)
      payload.append('password', loginForm.password)

      const response = await axios.post(`${API_URL}/user/login`, payload, {
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      })

      const token = response.data.access_token
      localStorage.setItem(tokenStorageKey, token)
      setAuthToken(token)
      setLoginForm({ identifier: '', password: '' })
      setView('todos')
    } catch (err) {
      handleError('Login failed. Please check your credentials.')
    } finally {
      setLoading(false)
    }
  }

  const handleRegister = async (event) => {
    event.preventDefault()
    setLoading(true)
    if (!registerForm.username || !registerForm.email || !registerForm.password) {
      handleError('Please fill in all registration fields.')
      setLoading(false)
      return
    }

    try {
      await axios.post(`${API_URL}/user/register`, registerForm)
      setRegisterForm({ username: '', email: '', password: '' })
      setView('login')
      handleError('Registration successful. Please log in.')
    } catch (err) {
      handleError('Registration failed. Email or username may already be in use.')
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    localStorage.removeItem(tokenStorageKey)
    setAuthToken('')
    setTodos([])
    setView('login')
  }

  const createTodo = async (event) => {
    event.preventDefault()
    if (!newTodoTitle.trim()) {
      handleError('Todo title cannot be empty.')
      return
    }

    try {
      const response = await axios.post(
        `${API_URL}/todos/`,
        { title: newTodoTitle.trim(), completed: false },
        { headers: authHeaders }
      )
      setTodos((current) => [...current, response.data])
      setNewTodoTitle('')
    } catch (err) {
      handleError('Could not create todo.')
    }
  }

  const toggleTodo = async (todo) => {
    try {
      const response = await axios.put(
        `${API_URL}/todos/${todo.id}`,
        { title: todo.title, completed: !todo.completed },
        { headers: authHeaders }
      )
      setTodos((current) => current.map((item) => (item.id === todo.id ? response.data : item)))
    } catch (err) {
      handleError('Could not update todo.')
    }
  }

  const deleteTodo = async (todoId) => {
    try {
      await axios.delete(`${API_URL}/todos/${todoId}`, { headers: authHeaders })
      setTodos((current) => current.filter((item) => item.id !== todoId))
    } catch (err) {
      handleError('Could not delete todo.')
    }
  }

  const authSection = authToken ? (
    <div className="top-bar">
      <button className="secondary" onClick={handleLogout}>
        Logout
      </button>
    </div>
  ) : null

  return (
    <div className="app-shell">
      <div className="card">
        <header>
          <h1>Todo App</h1>
          {authSection}
        </header>

        {error && <div className="error-banner">{error}</div>}

        {authToken ? (
          <div>
            <form className="todo-form" onSubmit={createTodo}>
              <input
                type="text"
                placeholder="New todo title"
                value={newTodoTitle}
                onChange={(event) => setNewTodoTitle(event.target.value)}
              />
              <button type="submit" disabled={loading}>
                Add Todo
              </button>
            </form>

            {loading ? (
              <p>Loading...</p>
            ) : todos.length === 0 ? (
              <p>You have no todos yet.</p>
            ) : (
              <ul className="todo-list">
                {todos.map((todo) => (
                  <li key={todo.id} className={todo.completed ? 'completed' : ''}>
                    <button className="checkbox" onClick={() => toggleTodo(todo)}>
                      {todo.completed ? '✓' : '○'}
                    </button>
                    <span>{todo.title}</span>
                    <button className="delete-button" onClick={() => deleteTodo(todo.id)}>
                      Delete
                    </button>
                  </li>
                ))}
              </ul>
            )}
          </div>
        ) : (
          <div>
            <div className="view-switch">
              <button className={view === 'login' ? 'active' : ''} onClick={() => setView('login')}>
                Login
              </button>
              <button className={view === 'register' ? 'active' : ''} onClick={() => setView('register')}>
                Register
              </button>
            </div>

            {view === 'login' ? (
              <form className="auth-form" onSubmit={handleLogin}>
                <label>
                  Email or Username
                  <input
                    value={loginForm.identifier}
                    onChange={(event) => setLoginForm({ ...loginForm, identifier: event.target.value })}
                    required
                  />
                </label>
                <label>
                  Password
                  <input
                    type="password"
                    value={loginForm.password}
                    onChange={(event) => setLoginForm({ ...loginForm, password: event.target.value })}
                    required
                  />
                </label>
                <button type="submit" disabled={loading}>
                  Login
                </button>
              </form>
            ) : (
              <form className="auth-form" onSubmit={handleRegister}>
                <label>
                  Username
                  <input
                    value={registerForm.username}
                    onChange={(event) => setRegisterForm({ ...registerForm, username: event.target.value })}
                    required
                  />
                </label>
                <label>
                  Email
                  <input
                    type="email"
                    value={registerForm.email}
                    onChange={(event) => setRegisterForm({ ...registerForm, email: event.target.value })}
                    required
                  />
                </label>
                <label>
                  Password
                  <input
                    type="password"
                    value={registerForm.password}
                    onChange={(event) => setRegisterForm({ ...registerForm, password: event.target.value })}
                    required
                  />
                </label>
                <button type="submit" disabled={loading}>
                  Register
                </button>
              </form>
            )}
          </div>
        )}
      </div>
    </div>
  )
}

export default App
