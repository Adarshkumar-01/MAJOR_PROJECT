import { useEffect,useState } from "react"

import { useParams } from "react-router-dom"

import WorkspaceNavbar from "../components/coding/WorkspaceNavbar"

import ProblemPanel from "../components/coding/ProblemPanel"

import CodeEditor from "../components/coding/CodeEditor"

import ResultPanel from "../components/coding/ResultPanel"

import AIActionBar from "../components/coding/AIActionBar"

import usePracticeStore from "../store/practiceStore"

import { getAdaptiveProblem }
from "../api/adaptiveApi"

import { submitCode,
    generateAIReview,
    generateAnalysis,
    generateOptimization,
    generatePlagiarism}
from "../api/submissionApi"

import AIDrawer
from "../components/coding/AIDrawer"

import AnalysisPanel
from "../components/coding/drawers/AnalysisPanel"

import AIReviewPanel
from "../components/coding/drawers/AIReviewPanel"

import PlagiarismPanel
from "../components/coding/drawers/PlagiarismPanel"

import DecisionPanel
from "../components/coding/DecisionPanel"

import ProgressTracker
from "../components/coding/ProgressTracker"

import OptimizationPanel
from "../components/coding/drawers/OptimizationPanel"


function Practice() {

  const { conceptId } = useParams()
  const [aiReview, setAiReview] = useState(null)
  const [generatingReview, setGeneratingReview] = useState(false)
  const [analysis, setAnalysis] = useState(null)
  const [generatingAnalysis, setGeneratingAnalysis] = useState(false)
  const [optimization, setOptimization] = useState(null)
  const [generatingOptimization, setGeneratingOptimization] = useState(false)
  const [plagiarism, setPlagiarism] = useState(null)
  const [generatingPlagiarism, setGeneratingPlagiarism] = useState(false)


  const {

    code,

    currentProblem,

    loadingProblem,

    submissionResult,

    submitting,

    setCode,

    setProblem,

    setLoadingProblem,

    setSubmissionResult,

    setSubmitting,

    activeDrawer,

    setActiveDrawer,

  } = usePracticeStore()

  // Initial Java Template

  useEffect(() => {

  const savedDraft = localStorage.getItem(

    `code-draft-${conceptId}`
  )

  if (savedDraft) {

    setCode(savedDraft)

  } else {

    setCode(

`public class Main {

    public static void main(String[] args) {

    }
}`
    )
  }

}, [conceptId])

useEffect(() => {

  const timeout = setTimeout(() => {

    localStorage.setItem(

      `code-draft-${conceptId}`,

      code
    )

  }, 500)



  return () => clearTimeout(timeout)

}, [code, conceptId])
 const handleSubmit = async () => {

    try {

      setSubmitting(true)
      console.log("Current Problem:", currentProblem);
      console.log("Question ID:", currentProblem?.question_id);
      const result =
        await submitCode({
    question_id: currentProblem.question_id,

    concept_id: Number(conceptId),

    code,

    difficulty: currentProblem.difficulty
})
      console.log(result)
      setSubmissionResult(
        result
      )
      setAiReview(null)
      setAnalysis(null)
      setOptimization(null)
      setPlagiarism(null)

    } catch (err) {

      console.error(err)

    } finally {

      setSubmitting(false)
    }
}

const handleGenerateAIReview = async () => {

    console.log("GENERATE AI REVIEW CLICKED")
    console.log("Submission Result:", submissionResult)
    console.log(
        "Submission ID:",
        submissionResult?.submission_id
    )

    if (!submissionResult?.submission_id) {
        console.error("NO SUBMISSION ID")
        return
    }

    try {

        setGeneratingReview(true)

        console.log("Calling AI Review API...")

        const data = await generateAIReview(
            submissionResult.submission_id
        )

        console.log("AI Review Response:", data)

        setAiReview(data.ai_review)

    } catch (error) {

        console.error(
            "AI Review Error:",
            error
        )

    } finally {

        setGeneratingReview(false)
    }
}


const handleGenerateAnalysis = async () => {

    console.log("GENERATE ANALYSIS CLICKED")

    if (!submissionResult?.submission_id) {

        console.error("NO SUBMISSION ID")

        return
    }

    try {

        setGeneratingAnalysis(true)

        const data = await generateAnalysis(
            submissionResult.submission_id
        )

        console.log(
            "Analysis Response:",
            data
        )

        setAnalysis(data.analysis)

    } catch (error) {

        console.error(
            "Analysis Error:",
            error
        )

    } finally {

        setGeneratingAnalysis(false)
    }
}

const handleGenerateOptimization = async () => {

    console.log("GENERATE OPTIMIZATION CLICKED")

    if (!submissionResult?.submission_id) {

        console.error("NO SUBMISSION ID")

        return
    }

    try {

        setGeneratingOptimization(true)

        const data = await generateOptimization(
            submissionResult.submission_id
        )

        console.log(
            "Optimization Response:",
            data
        )

        setOptimization(data.optimization)

    } catch (error) {

        console.error(
            "Optimization Error:",
            error
        )

    } finally {

        setGeneratingOptimization(false)
    }
}

const handleGeneratePlagiarism = async () => {

    console.log("GENERATE PLAGIARISM CLICKED")

    if (!submissionResult?.submission_id) {

        console.error("NO SUBMISSION ID")

        return
    }

    try {

        setGeneratingPlagiarism(true)

        const data = await generatePlagiarism(
            submissionResult.submission_id
        )

        console.log(
            "Plagiarism Response:",
            data
        )

        setPlagiarism(data.plagiarism)

    } catch (error) {

        console.error(
            "Plagiarism Error:",
            error
        )

    } finally {

        setGeneratingPlagiarism(false)
    }
}
  // Fetch Adaptive Problem

  const fetchProblem = async (  sameLevel = false) => {

  try {

    setLoadingProblem(true)

    const data =
      await getAdaptiveProblem(
        conceptId,
        sameLevel
      )
      console.log("Practice API Response:", data)
if (data.completed) {

  setProblem({

    completed: true,

    message: data.message
  })

} else if (data.error) {

  setProblem({

    error: data.error,

    detail: data.detail
  })

} else {

  setProblem(
    data
  )
}

  } catch (err) {

    console.error(err)

  } finally {

    setLoadingProblem(false)
  }
}
    useEffect(() => {

    fetchProblem()

    }, [conceptId])
  const autosaveStatus =
  "Autosave Active"

  const renderDrawerContent = () => {

  if (!submissionResult) {

    return (

      <div className="text-gray-400">

        Submit code first.
      </div>
    )
  }

  switch (activeDrawer) {

    case "Analysis":

    return (

        <AnalysisPanel

            analysis={analysis}

            generating={generatingAnalysis}

            onGenerate={handleGenerateAnalysis}

        />

    )

    case "AI Review":

      return (

        <AIReviewPanel

        review={aiReview}

        generating={generatingReview}

        onGenerate={handleGenerateAIReview}

        />
        )
    case "Optimization":

    return (

        <OptimizationPanel

            optimization={optimization}

            generating={generatingOptimization}

            onGenerate={handleGenerateOptimization}

        />

    )
    case "Plagiarism":

    return (
        <PlagiarismPanel
            plagiarism={plagiarism}
            generating={generatingPlagiarism}
            onGenerate={handleGeneratePlagiarism}
        />
    )

    default:

    return null
    }
}
console.log(currentProblem)
    return (

    <div className="space-y-6">

      {/* Navbar */}

      <WorkspaceNavbar

  autosaveStatus={
    autosaveStatus
  }

  onSubmit={handleSubmit}

  submitting={submitting}

  conceptTitle={
  currentProblem?.concept
}

difficulty={
  currentProblem
    ?.difficulty
}
  conceptId={conceptId}
/>

      {/* Workspace */}

        <div className="grid grid-cols-12 gap-6">

        {/* Problem Panel */}

        <div className="col-span-4">

            <ProblemPanel

            problem={currentProblem}

            loading={loadingProblem}
            />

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

        <ResultPanel  result={submissionResult} />
        <ProgressTracker

  progress={
    currentProblem?.practice_progress
  }
/>
        <DecisionPanel

  decision={
    submissionResult?.decision
  }
  isSuccess={
  submissionResult?.execution?.error === ""
}

  conceptId={conceptId}

  currentDifficulty={
    currentProblem?.difficulty
  }

  onNextDifficulty={() => {

    setSubmissionResult(null)

    fetchProblem(false)
  }}

  onNewProblem={() => {

    setSubmissionResult(null)

    fetchProblem(true)
  }}

  onRetry={() => {

    setSubmissionResult(null)
  }}
/>

      {/* AI Actions */}

      <AIActionBar  onOpenDrawer={setActiveDrawer }/>
      <AIDrawer

  isOpen={!!activeDrawer}

  onClose={() =>

    setActiveDrawer(null)
  }

  title={activeDrawer}
>

  <div className="text-gray-300 leading-7">

    

     {renderDrawerContent()}

  </div>

</AIDrawer>

    </div>
  )
}

export default Practice

