function CodeBlock({ code }) {

  return (

    <pre className="bg-black/40 border border-white/10 rounded-2xl p-5 overflow-x-auto text-sm text-cyan-300">

      <code>

        {code}

      </code>

    </pre>
  )
}

export default CodeBlock