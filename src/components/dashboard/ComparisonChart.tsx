import ReactEChartsCore from 'echarts-for-react/lib/core';
import { BarChart } from 'echarts/charts';
import { GridComponent, LegendComponent, TooltipComponent } from 'echarts/components';
import * as echarts from 'echarts/core';
import { CanvasRenderer } from 'echarts/renderers';
import { Row } from '../../bench/compare';
import { formatValue } from '../../bench/metrics';
import { Summary } from '../../bench/results';

echarts.use([BarChart, CanvasRenderer, GridComponent, LegendComponent, TooltipComponent]);

/**
 * The colour of a backend: it follows the backend, wherever it is drawn.
 * Blue and orange are the first two steps of the categorical palette, told
 * apart with any colour vision; the legend and the table name them too.
 */
export const BACKEND_COLORS: Record<string, string> = {
  yjs: '#257de0',
  loro: '#f47230',
};

const TEXT = '#666666';
const GRID = '#e6e6e6';

type Props = {
  rows: Row[];
  baseName: string;
  otherName: string;
};

function spread(summary: Summary | undefined, unit: Row['unit']): string {
  if (!summary) {
    return 'not measured';
  }
  const median = formatValue(summary.median, unit);
  return summary.values.length > 1 && summary.min !== summary.max
    ? `${median} (${formatValue(summary.min, unit)} to ${formatValue(summary.max, unit)})`
    : median;
}

/**
 * Two backends, metric by metric. The metrics have different units, so each
 * pair of bars is scaled to the larger of the two: a bar's length says how the
 * backends compare on that metric, the tooltip and the table give the values.
 */
export const ComparisonChart = ({ rows, baseName, otherName }: Props): JSX.Element => {
  const drawn = rows.filter(row => row.base && row.other);
  const scaled = (pick: (row: Row) => Summary) =>
    drawn.map(row => {
      const largest = Math.max(row.base!.median, row.other!.median);
      return largest > 0 ? (pick(row).median / largest) * 100 : 0;
    });
  const series = (name: string, pick: (row: Row) => Summary) => ({
    name,
    type: 'bar' as const,
    data: scaled(pick),
    barMaxWidth: 14,
    barGap: '15%',
    itemStyle: { color: BACKEND_COLORS[name] ?? TEXT, borderRadius: [0, 4, 4, 0] },
  });
  const option = {
    animation: false,
    legend: { top: 0, left: 0, itemWidth: 12, itemHeight: 12, textStyle: { color: TEXT } },
    grid: { left: 8, right: 24, top: 32, bottom: 8, containLabel: true },
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'shadow' },
      formatter: (items: Array<{ dataIndex: number }>) => {
        const row = drawn[items[0].dataIndex];
        return [
          `<b>${row.label}</b>`,
          `${baseName}: ${spread(row.base, row.unit)}`,
          `${otherName}: ${spread(row.other, row.unit)}`,
          row.better ? `${row.better} is better` : '',
        ]
          .filter(Boolean)
          .join('<br/>');
      },
    },
    xAxis: {
      type: 'value',
      max: 100,
      axisLabel: { formatter: '{value}%', color: TEXT },
      splitLine: { lineStyle: { color: GRID } },
    },
    yAxis: {
      type: 'category',
      inverse: true,
      data: drawn.map(row => row.label),
      axisTick: { show: false },
      axisLine: { lineStyle: { color: GRID } },
      axisLabel: { color: TEXT },
    },
    series: [series(baseName, row => row.base!), series(otherName, row => row.other!)],
  };
  return (
    <ReactEChartsCore
      echarts={echarts}
      option={option}
      style={{ height: 56 + drawn.length * 40 }}
      notMerge={true}
      lazyUpdate={true}
    />
  );
};

export default ComparisonChart;
