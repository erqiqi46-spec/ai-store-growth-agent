export default function DiagnosisPage() {
  return (
    <>
      <h1 className="page-title">诊断报告</h1>
      <div className="grid">
        <div className="card">
          <h2>门店增长评分：72分</h2>
          <p className="muted">你的门店适合先做“老板真诚型IP + 套餐解释 + 顾客故事”。</p>
        </div>
        <div className="card">
          <h2>最大机会</h2>
          <p>同城火锅内容里，顾客故事、老板解释价格、员工真实日常正在上涨。</p>
        </div>
        <div className="card">
          <h2>当前问题</h2>
          <p>不要只拍菜品和环境，要加入人、故事和明确的评论转化动作。</p>
        </div>
        <div className="card">
          <h2>下一步</h2>
          <p>今天拍一条“为什么我们不做低价火锅套餐”，结尾引导评论“套餐”。</p>
        </div>
      </div>
    </>
  );
}
