import { MetricCard } from "@/components/common/MetricCard";

export default function DashboardPage() {
  return (
    <>
      <h1 className="page-title">今天的增长任务</h1>
      <div className="grid">
        <MetricCard title="今日推荐" value="拍一条套餐解释视频" note="预计10分钟，5个镜头" />
        <MetricCard title="趋势机会" value="顾客故事 +327%" note="成都火锅近7天上涨" />
        <MetricCard title="转化动作" value="评论“套餐”" note="领取真实菜单明细" />
      </div>
    </>
  );
}
