'use client';

interface TooltipProps {
  data: string;
  show: boolean;
}

export default function Tooltip({ data, show }: TooltipProps) {
  if (!show || !data) return null;
  return <div className="tooltip">💡 {data}</div>;
}
