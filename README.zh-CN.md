# Socratic Forge

[English](README.md) | [简体中文](README.zh-CN.md)

Socratic Forge 是一组给 AI agent 用的 markdown skills，用来帮助人类和 AI 协作完成任务。

它解决的是一个很常见的问题：AI 能把事情做完，但用户不知道过程里哪些地方重要、哪些地方有风险、进度走到哪一步、下一次该怎么判断。

这个项目不想把 agent 变成老师，也不想把用户留在黑箱外面。主线仍然是把事情做完。只是在做的过程中，agent 会把少数关键判断点摊开，让用户能跟上进度、看见路线、做出选择，并逐渐接手。

如果用户本来就是外行，它也会顺手完成一件额外的事：围绕当前任务，让用户入门这个领域里最必要的知识，而不是先上一整门课。

项目负责人 / maintainer：[@xiaruizhan](https://github.com/xiaruizhan)。

## 可以怎么用

- 发布或整理一个 GitHub 项目，同时避免把本地记录、API key、实验结果误传上去；
- 调试一段陌生代码，让用户知道现在排查的是数据、环境还是逻辑；
- 阅读跨领域材料，先掌握下一步判断需要的概念；
- 做 benchmark 或实验设计，把“看起来不错”变成可检查的标准；
- 在长任务中保留进度、风险和下一步决策。

一句话说，它不是让 AI 静默替你做完，而是让你和 AI 一起把事情做完，并且过程中更清楚自己在做什么。

## 一个例子

用户说：

> 我有一个项目文件夹，想发到 GitHub，但我不太懂 Git。请帮我发布。

普通 agent 很可能直接给一组命令：

```bash
git init
git add .
git commit -m "initial commit"
git remote add origin ...
git push -u origin main
```

这不一定错，但风险在于：用户不知道 `git add .` 会选中什么，也不知道哪些文件不该上传。

Socratic Forge 会先做两件事：

```text
我可以处理命令。先确认两个会影响安全的问题：

1. 仓库先 private 还是 public？
2. 有没有 AGENTS.md、history/、.env、results/ 这类不能上传的文件？

过程中我只解释三个 Git 动作：
- add：选择下次快照包含哪些文件
- commit：在本地保存这次快照
- push：把快照上传到 GitHub
```

然后它继续执行检查 `.gitignore`、暂存公开文件、提交、推送。中间只在必要处给短 checkpoint：

```text
Progress
- Task: private GitHub repo created
- Uploaded: README, skills, docs
- Kept local: AGENTS.md, history/, results/
- Next: decide whether to keep private or prepare a public release
```

用户最后得到的是一个真的仓库，也知道下次发布时最该看什么。

## Skill 架构

```text
socratic-co-learning
  ├─ user-profile-modeling         # 画像门：调节节奏、重复、风险检查和交接
  ├─ conceptual-clarification      # 概念门：先把影响判断的词说清
  └─ hypothesis-driven-reasoning   # 假设门：把不确定性变成下一步测试
```

### `socratic-co-learning`

主 skill。负责推进任务、显示进度、决定什么时候暂停解释，什么时候继续动手。

它的优先级是：

1. 任务要往前走；
2. 用户要知道当前路线和风险；
3. 用户只学下一步判断需要的东西。

### `user-profile-modeling`

支持 skill。它不是人格测试，只是一个工作画像：

- 用户对领域熟不熟；
- 现在希望快一点还是解释多一点；
- 哪些选择必须由用户判断；
- 哪些概念之后需要自然重复；
- 用户是否开始过载、焦虑或假装懂了。

它可以一开始问 1-3 个问题，也可以先做事再根据对话更新。

### `conceptual-clarification`

当一个词影响决策时触发，比如：

- “能不能上传”
- “够不够好”
- “baseline”
- “accuracy”
- “measurement”

目标不是讲一节概念课，而是形成当前任务可用的工作定义。

### `hypothesis-driven-reasoning`

当存在多个可能解释或路线时触发，比如：

- bug 是数据、环境还是逻辑导致的？
- 模型效果不好，是模型问题还是标签体系问题？
- 下一步该收集证据，还是可以直接推进？

目标是选出最便宜、最能区分路线的下一步测试。

## 安装

从 GitHub 一行安装：

```bash
curl -fsSL https://raw.githubusercontent.com/xiaruizhan/socratic-forge/main/scripts/install-skills.sh | bash -s -- codex
```

Claude Code：

```bash
curl -fsSL https://raw.githubusercontent.com/xiaruizhan/socratic-forge/main/scripts/install-skills.sh | bash -s -- claude
```

从本地仓库安装：

Codex：

```bash
mkdir -p ~/.agents/skills
cp -R skills/* ~/.agents/skills/
```

Claude Code：

```bash
mkdir -p ~/.claude/skills
cp -R skills/* ~/.claude/skills/
```

显式调用：

```text
Use $socratic-co-learning to help me finish this task while keeping me oriented.
```

支持隐式触发的环境会读取 `SKILL.md` 的 description。Codex 还会使用 `agents/openai.yaml` 中的界面和调用策略元数据。

## Benchmark

项目里有一个早期 benchmark runner，用来比较：

- baseline agent；
- verbose agent；
- Socratic Forge。

已有任务：

- `ml_sentiment_analysis`：产品经理新手做情感分析原型；
- `quantum_measurement`：有线性代数基础的用户理解量子测量。

运行示例：

```bash
export CODEX_API_URL="https://your-api.example/v1"
export CODEX_API_KEY="..."
export CODEX_MODEL="..."

python3 tools/run_learning_benchmark.py \
  --benchmark ml_sentiment_analysis \
  --mode socratic_forge \
  --turns 2
```

结果会输出 JSON 和 Markdown 对话记录到 `results/`。该目录默认不进入 Git。

当前 benchmark 还在收紧。早期版本给 baseline 和 verbose agent 的分数也很高，这反而暴露了一个有用问题：rubric 太奖励“讲得完整”，不够奖励“用户能独立迁移和判断”。现在已经加入迁移测试和依赖度惩罚。

详见 [docs/benchmark-smoke-report.md](docs/benchmark-smoke-report.md)。

## 参与贡献

欢迎提交 PR，尤其是这些方向：

- 更难、更真实的 benchmark；
- 更严格的 judge prompt；
- 真实任务对话记录；
- 教育心理学、学习科学、认知负荷方面的审阅；
- 符合当前架构的新 skill；
- README、文档和示例改进。

贡献方式见 [CONTRIBUTING.md](CONTRIBUTING.md)。

简单说：fork 仓库，开分支，提交 PR。维护者 review 后合并。普通 contributor 可以提交 PR，但不会直接 merge 到 `main`。如果仓库仍是 private，需要先由维护者添加访问权限；公开后则可以走常规 fork + PR 流程。

## License

MIT
