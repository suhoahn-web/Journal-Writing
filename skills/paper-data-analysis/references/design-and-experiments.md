# Design document and experiment ladder

## Design document sections

1. Question, in one sentence, and the hypotheses as testable statements (H1 shape of the cost curve, H2 complement or substitute, H3 which channel carries the value).
2. Setting: the decision-maker, what it must do, the sources it can use, and what is assumed because it is private (for example a flat load).
3. Model: stages, variables, objective and constraints, written out; what is sunk between stages; how real-time settlement works.
4. Experimental variable: how it is controlled. A ladder from perfect foresight through controlled synthetic levels to naive baselines lets cost be traced as a continuous function of accuracy, and the baselines place real, implementable alternatives on the same curve. Control more than one property of the variable when the literature says shape matters (size, bias, persistence).
5. Decision rules: when the value of an input depends on how it is used, solve every rung under at least two rules (for example point and quantile planning) rather than one.
6. Base case and scenario grid, one dimension at a time, with the source of every parameter.
7. Metrics and units; report in the unit the field uses and in one convertible unit (per kWh of load, per MWh of generation, percent of cost).
8. Target journal cascade ([principle 20](../../../PRINCIPLES.md)) and the paper type the results will support; argue each rung from recent articles of that journal on the same topic, found by filtering a scholarly index by journal and with authors checked on Crossref.
9. Contributions, two or three, each with a reference paper (for information-systems journals, design-science and predictive-analytics positions such as Hevner et al., 2004; Gregor & Hevner, 2013; Shmueli & Koppius, 2011), a differentiation table against the closest papers, and expected reviewer objections with risk, whether the design blocks them, and the papers for the answer. High-risk objections are blocked by changing data or design before running.
10. Decisions for the user, each with the recommended option.

## Rounds

- Round 1 after design confirmation; round 2 after the literature review; later rounds only for user-requested extensions.
- A new round reproduces the previous base case before anything else is reported.
- Never delete an earlier round; mark it superseded.
- An experiment that needs the user's own model or files is a separate rung, scheduled after the draft if the user prefers, with a note in the results and limitations.

## Validation before the grid

- Loaders, model, metrics and evaluation loop are separate modules; only the loader changes between datasets.
- Synthetic data with a planted signal (for example one unit's past sales explaining another's next-day sales) must be recovered by the method; failure means a code or design error. Record it as a code check, never as a finding.
- Automated tests: no future information in training, metric formulas against hand-computed cases, theoretical properties of the core computation, loaders on dummy files.
- Runtime per data size, so full runs versus samples are decided in advance.

## Ablation and reproducibility

- When a complex model is proposed, remove its components one at a time; studies that did this found that simpler variants often matched the full model (Zeng et al., 2023 [C]; Tan et al., 2024 [C]).
- A reproducibility package (data or access route, code, environment, README, one script per table and figure) follows the field's call for reproducible forecasting research (Boylan et al., 2015); check the target journal's own policy rather than assuming it.

## Example: forecasting studies

Rolling-origin evaluation without leakage and common evaluation pitfalls (Hewamalage, Ackermann & Bergmeir, 2023); when cross-validation is valid for autoregressive models (Bergmeir, Hyndman & Koo, 2018); simple statistical benchmarks next to new models (Makridakis, Spiliotis & Assimakopoulos, 2022). For another field, find that field's methodology review first and build a checklist of the same depth.

## Sources

- Bergmeir, C., Hyndman, R. J., & Koo, B. (2018). A note on the validity of cross-validation for evaluating autoregressive time series prediction. *Computational Statistics & Data Analysis*, 120, 70–83.
- Boylan, J. E., Goodwin, P., Mohammadipour, M., & Syntetos, A. A. (2015). Reproducibility in forecasting research. *International Journal of Forecasting*, 31(1), 79–90.
- Gregor, S., & Hevner, A. R. (2013). Positioning and presenting design science research for maximum impact. *MIS Quarterly*, 37(2), 337–355.
- Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly*, 28(1), 75–105.
- Hewamalage, H., Ackermann, K., & Bergmeir, C. (2023). Forecast evaluation for data scientists: Common pitfalls and best practices. *Data Mining and Knowledge Discovery*, 37(2), 788–832.
- Makridakis, S., Spiliotis, E., & Assimakopoulos, V. (2022). M5 accuracy competition: Results, findings, and conclusions. *International Journal of Forecasting*, 38(4), 1346–1364.
- Shmueli, G., & Koppius, O. R. (2011). Predictive analytics in information systems research. *MIS Quarterly*, 35(3), 553–572.
- [C] Tan, M., Merrill, M. A., Gupta, V., Althoff, T., & Hartvigsen, T. (2024). Are language models actually useful for time series forecasting? *Advances in Neural Information Processing Systems*, 37.
- [C] Zeng, A., Chen, M., Zhang, L., & Xu, Q. (2023). Are transformers effective for time series forecasting? *Proceedings of the AAAI Conference on Artificial Intelligence*, 37(9). https://doi.org/10.1609/aaai.v37i9.26317
