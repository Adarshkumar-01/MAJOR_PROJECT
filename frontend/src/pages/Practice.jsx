import { useEffect } from "react"

import WorkspaceNavbar from "../components/coding/WorkspaceNavbar"

import ProblemPanel from "../components/coding/ProblemPanel"

import CodeEditor from "../components/coding/CodeEditor"

import ResultPanel from "../components/coding/ResultPanel"

import AIActionBar from "../components/coding/AIActionBar"

import usePracticeStore from "../store/practiceStore"

function Practice() {

  const {

    code,

    setCode

  } = usePracticeStore()

  // Initial Java Template

  useEffect(() => {

    if (!code) {

      setCode(

`public class Main {

    public static void main(String[] args) {

    }
}`
      )
    }

  }, [])

  return (

    <div className="space-y-6">

      {/* Navbar */}

      <WorkspaceNavbar />

      {/* Workspace */}

      <div className="grid grid-cols-12 gap-6">

        {/* Problem Panel */}

        <div className="col-span-4">

          <ProblemPanel />

        </div>

        {/* Editor */}

        <div className="col-span-8">

          <CodeEditor

            code={code}

            setCode={setCode}
          />

        </div>

      </div>

      {/* Results */}

      <ResultPanel />

      {/* AI Actions */}

      <AIActionBar />

    </div>
  )
}

export default Practice