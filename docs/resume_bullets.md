# Resume & LinkedIn Optimization

## 📄 Resume Bullet Points

**Project Title:** NetPredict-RTL: AI-Driven Pre-Routing Delay Estimator
**Skills:** Python, NetworkX, XGBoost, Scikit-Learn, Graph Algorithms, EDA

*   Architected **NetPredict-RTL**, a machine learning pipeline that models post-synthesis FPGA netlists as directed graphs to predict pre-routing delays, saving hours of iterative compile time.
*   Engineered a synthetic FPGA dataset generator simulating topological structures of LUTs and Flip-Flops, mimicking physical congestion and force-directed placement delays.
*   Implemented a topological feature extraction engine calculating Graph PageRank, betweenness centrality, and fan-out cone depth across the netlist data.
*   Trained an **XGBoost Regressor** that predicts final routing delay with an **R² score of 0.92** and an RMSE of 0.25ns, providing immediate feedback on timing violations.
*   Containerized the evaluation and testing pipeline via GitHub Actions, establishing a reproducible CI/CD workflow common in modern Electronic Design Automation (EDA) software.

## 💼 LinkedIn Post

> I'm excited to share a new project bridging Machine Learning and Hardware Design: **NetPredict-RTL**! 🚀
> 
> A major pain point in FPGA development is waiting hours for Place and Route (P&R) to finish, only to discover timing violations. 
> 
> To solve this, I built a graph-based ML tool that predicts the routing delay of a path *immediately* after synthesis. It works by modeling the netlist as a Directed Acyclic Graph, extracting structural features (like betweenness centrality and topological depth), and feeding them into an XGBoost regression model.
> 
> 🔹 **Tech:** Python, NetworkX, XGBoost, Scikit-Learn
> 🔹 **Result:** Achieved an R² of 0.92 for delay estimation!
> 
> 🔗 **GitHub Repository:** [Link]
> 
> If you work in EDA, ML for Hardware, or AWS FPGA instances, I'd love to hear your thoughts on AI-driven timing closure!
> 
> #FPGADesign #MachineLearning #EDA #ElectronicDesignAutomation #XGBoost #NITWarangal
