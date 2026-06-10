export function MetricCard({ title, value, note }: { title: string; value: string; note?: string }) {
  return (
    <div className="card">
      <div className="muted">{title}</div>
      <h2>{value}</h2>
      {note ? <p className="muted">{note}</p> : null}
    </div>
  );
}
