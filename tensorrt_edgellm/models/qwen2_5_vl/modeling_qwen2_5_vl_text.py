# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
from ..default.modeling_default import CausalLM as _BaseQwen25VLLanguageModel


class Qwen25VLLanguageModel(_BaseQwen25VLLanguageModel):
    """Qwen2.5-VL 语言模型，启用 hidden_states 输出（用于 Orin 部署优化）"""
    emit_hidden_states = True


__all__ = ["Qwen25VLLanguageModel"]
