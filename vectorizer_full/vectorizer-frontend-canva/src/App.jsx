import React, {useState} from 'react'

export default function App(){
  const [file, setFile] = useState(null)
  return (
    <div className="app">
      <header className="header">
        <h1>Vectorizer — Canva UI (Demo)</h1>
      </header>
      <main className="main">
        <aside className="sidebar">
          <button>Upload</button>
        </aside>
        <section className="editor">
          <input type="file" onChange={e=>setFile(e.target.files[0])} />
          <div className="canvas-preview">
            <p>Preview</p>
            <p>Example input included: example_input.svg</p>
          </div>
        </section>
      </main>
    </div>
  )
}
