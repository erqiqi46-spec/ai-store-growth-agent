export default function TrendRadarPage() {
  const trends = [
    ["顾客故事", "+327%", "拍老顾客生日聚餐故事"],
    ["员工故事", "+218%", "拍服务员视角的一天"],
    ["菜品展示", "-43%", "减少纯菜品展示"]
  ];
  return (
    <>
      <h1 className="page-title">趋势雷达</h1>
      <div className="grid">
        {trends.map(([name, growth, action]) => (
          <div className="card" key={name}>
            <h2>{name}</h2>
            <p>{growth}</p>
            <p className="muted">{action}</p>
          </div>
        ))}
      </div>
    </>
  );
}
