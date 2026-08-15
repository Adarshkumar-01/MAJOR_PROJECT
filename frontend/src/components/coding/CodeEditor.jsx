import Editor from "@monaco-editor/react"

function CodeEditor({

  code,

  setCode
}) {

  return (

    <div className="h-[650px] rounded-2xl overflow-hidden border border-white/10">

      <Editor

        height="100%"

        defaultLanguage="java"

        theme="vs-dark"

        value={code}

        onChange={(value) =>

          setCode(value || "")
        }

        options={{

          fontSize: 15,

          minimap: {
            enabled: false,
          },

          smoothScrolling: true,

          scrollBeyondLastLine: false,

          fontFamily:
            "Fira Code, monospace",

          padding: {
            top: 20,
          },
        }}
      />

    </div>
  )
}

export default CodeEditor