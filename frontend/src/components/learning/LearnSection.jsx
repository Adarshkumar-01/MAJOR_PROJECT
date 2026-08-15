import GlassCard from "../common/GlassCard"

function LearnSection({

  title,

  children
}) {

  return (

    <GlassCard>

      <h2 className="text-3xl font-bold mb-6">

        {title}
      </h2>

      <div className="text-gray-300 leading-8 whitespace-pre-line">

        {children}
      </div>

    </GlassCard>
  )
}

export default LearnSection