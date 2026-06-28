# Empirical Analysis Workflow

## Typical Chapter Structure

For Chinese undergraduate theses using questionnaires:

```text
4.1 问卷设计与样本说明
4.1.1 问卷设计
4.1.2 样本基本情况
4.2 信度与效度检验
4.3 描述性统计分析
4.4 相关性分析
4.5 回归分析
4.6 实证结果小结
```

If the school template uses a simpler structure, merge sections rather than inventing new chapters.

## Interpretation Rules

### Sample Description

Do not merely repeat table values. Interpret whether the sample matches the research object:

```text
从样本结构看，货主企业、承运商和司机占比较高，说明样本主体与平台核心服务对象基本一致，能够较好反映X物流平台主要用户的服务体验。
```

### Reliability

Use cautious wording:

- `Cronbach's Alpha > 0.7`：量表信度可以接受。
- `Cronbach's Alpha > 0.8`：量表信度较好。
- `Cronbach's Alpha > 0.9`：量表内部一致性很高，但可提示题项可能存在相似度较高的问题。

### Validity

Common thresholds:

- `KMO > 0.6`：适合进行因子分析。
- `KMO > 0.8`：效度基础较好。
- `Bartlett球形检验 p < 0.05`：变量间相关性显著。

### Descriptive Statistics

Explain high/low dimensions and connect them to problems:

```text
描述性统计结果显示，响应性维度得分最低，说明用户对平台咨询答复、投诉处理和技术故障修复的体验评价相对较弱。这一结果表明，后续问题分析应重点关注反馈处理效率和跨部门协同机制。
```

### Correlation

Use correlation as relationship evidence, not causality:

```text
相关性分析结果表明，各服务质量维度均与整体服务质量评价呈显著正相关，说明用户对各维度体验越好，其整体评价通常越高。但相关性结果不能直接说明因果关系，仍需结合回归分析进一步判断影响程度。
```

### Regression

Report direction, significance, and relative importance:

```text
回归结果显示，响应性、可视性和可靠性对整体服务质量评价具有显著正向影响，其中响应性的标准化系数最高，说明问题反馈、投诉处理和技术支持是影响用户总体评价的重要因素。
```

## No-Data Rule

If the user has not provided actual data or output tables, do not invent results. Use placeholders:

```text
根据表4-X结果，Cronbach's Alpha为（填入数值），说明问卷量表的内部一致性（根据数值判断）。
```

## Linking Empirical Results To Later Chapters

Every empirical finding should map forward:

```text
低分维度 -> 服务质量问题
问题表现 -> 成因分析
成因分析 -> 提升对策
对策 -> 保障措施
```

This correspondence is more important than adding many statistical methods.
