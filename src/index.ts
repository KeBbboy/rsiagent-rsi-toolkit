import { Component } from "@prismshadow/penguin-core/plugin";
import type { Plugin } from "@prismshadow/penguin-core/plugin";

@Component({
  contributes: {
    "PluginLibraryModule.cards": [
      {
        id: "rsiagent-rsi-toolkit.card",
        title: "RSIAgent Toolkit",
        titleZh: "RSIAgent 自进化工具包",
        descriptionZh: "先广后深探索，将验证过的经验冻结后用于留出任务。",
        shortDescription: "Explore broadly, practise targeted tasks, and reuse frozen memory.",
        shortDescriptionZh: "先广后深探索，复用冻结记忆。",
        category: "rsi",
        icon: "icon.svg",
        quickStart: {
          prompt: "Use the rsiagent Skill to run its bundled deterministic Quick Start demo and report the broad verdicts, target retry, baseline and frozen-memory holdout results, and snapshot digest.",
          promptZh: "使用 rsiagent 技能运行自带的确定性演示，报告广度探索的判定、目标重试结果、基线和冻结记忆在留出任务上的结果，以及快照摘要。",
          skills: ["rsiagent"],
        },
        references: ["https://arxiv.org/abs/2609.15364", "https://github.com/AetherLabsAI/RSIAgent"],
      },
    ],
    "PluginLibraryModule.skills": [
      { id: "rsiagent-rsi-toolkit.skill.rsiagent", name: "rsiagent", path: "skills/rsiagent" },
    ],
  },
})
export class RsiAgentToolkitPlugin {}

export default { modules: [RsiAgentToolkitPlugin] } satisfies Plugin;
