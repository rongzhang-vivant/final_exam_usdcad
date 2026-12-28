# USD/CAD 汇率预测与对比分析

本系统预设的工作流程是通过一个长期运行的linux服务器，设置脚本自动下载获取每日更新的数据因子然后汇总到data文件夹中，再通过服务器上的已经拟合好的模型每日定期做汇率预测并将结果输出到个人电脑上作为参考。所有脚本通过github仓库进行控制和同步。

本仓库用于课程终结性考试。Notebook 是主要运行和展示入口，项目使用加美宏观与市场数据，对未来 USD/CAD 收益率进行预测，并比较线性回归、决策树、随机森林和梯度提升模型。

## 项目结构

- `notebooks/usdcad_analysis.ipynb`：实验分析、模型训练、比较与图表展示（待创建）。
- `src/`：可复用的数据获取/处理脚本。目前放入现有自动获取 USD/CAD 汇率脚本作为样板，由于其它脚本只是更改链接，其它皆为一样的内容，因此没有将所有数据获取写成py脚本。
- `data/raw/`：本地原始 CSV 数据，不提交到 Git。
- `data/processed/`：本地清洗、合并后的建模数据，不提交到 Git。
- `results/`：本地生成的图表和预测结果，不提交到 Git。

## 数据文件

目前已放入 `data/raw/`：

- `usdcad_daily.csv`：FRED `DEXCAUS`，每日加元/美元（1美元对应多少加元）。
- `rate_ca.csv`、`rate_usa.csv`：加拿大央行隔夜目标利率、美国联邦基金有效利率。
- `canada_2y_yield.csv`、`us_2y_yield.csv`：加美日频2年期政府债券收益率。
- `canada_cpi.csv`、`us_cpi.csv`：加拿大和美国月度 CPI。
- `canada_unemployment.csv`、`us_unemployment.csv`：加拿大和美国月度季调失业率。
- `wti_daily.csv`：WTI 日价格。
- `vix_daily.csv`：VIX 日收盘值。


## 运行环境与工作流

数据获取在 Quant-Lab Linux 服务器完成；建模、Notebook 展示和截图在 MacBook 的VS code中完成。

1. 在 Linux 服务器运行 `src/` 中的数据获取脚本，将数据保存到 `data/raw/`。
2. 将需要用于实验的 CSV 安全地传到 MacBook 项目目录的 `data/raw/`。
3. 在 MacBook 安装 `requirements.txt` 中列出的依赖，从头运行 Notebook。
4. 清洗并按日期对齐数据；月度宏观指标只从其可用/公布日期开始匹配，避免未来信息泄漏。
5. 在相同特征、目标和按时间顺序划分的训练/测试集上比较四个回归模型；将图表和指标保存到 `results/`。

## 代码与数据获取

除已有的 USD/CAD 自动获取脚本外，其他免费数据暂不重复编写独立下载脚本。我是根据以下来源下载 的CSV数据，并放入 `data/raw/`：

- 加拿大央行 Valet API：加拿大利率、加拿大2年期日频基准债券收益率（系列代码 `BD.CDN.2YR.DQ.YLD`）；[下载 CSV（自 2009-01-01 起）](https://www.bankofcanada.ca/valet/observations/BD.CDN.2YR.DQ.YLD/csv?start_date=2009-01-01)。API 文档见 <https://www.bankofcanada.ca/valet-api-how-to/>。
- FRED：美国联邦基金利率 `DFF`、美国2年期收益率 `DGS2`、美国 CPI `CPIAUCNS`、美国失业率 `UNRATE`、WTI `DCOILWTICO`、VIX `VIXCLS`、USD/CAD `DEXCAUS`。进入对应 FRED series 页面后选择 Download → CSV。
- Statistics Canada：CPI 表 18-10-0004-01；劳动力表 14-10-0287-01。筛选加拿大、总 CPI 或季调失业率后下载 CSV。

所有数据均为政府公开可查询及可下载的免费数据，本人只将其作为学习用途，不作为商用！

## Git 忽略规则

源数据、处理数据、模型产物、结果图和本地密钥均不上传。
