
# 建立已知示例的字母映射关系
examples = [
    ("ucoov", "queen"),
    ("pwgtfyoqg", "discovers"),
    ("vorq", "near"),
    ("yrjjoe", "valley"),
    ("pqrsfv", "dragon"),
    ("pqorzg", "dreams"),
    ("wvgwpo", "inside"),
    ("trgbjo", "castle"),
    ("gbcpovb", "student"),
    ("tqorbog", "creates"),
    ("bxo", "the"),
    ("zrswtrj", "magical"),
    ("pffq", "door"),
    ("sfjpov", "golden"),
    ("dfjjfig", "following"),
    ("nqwvtogg", "princess"),
    ("qorpg", "reads"),
    ("zegboqwfcg", "mysterious"),
    ("gotqob", "secret")
]

# 构建字母映射表
mapping = {}
for cipher, plain in examples:
    for c, p in zip(cipher, plain):
        if c in mapping:
            if mapping[c] != p:
                print(f"冲突: {c} -> {mapping[c]} vs {p}")
        else:
            mapping[c] = p

print("字母映射表:")
for k in sorted(mapping.keys()):
    print(f"  {k} -> {mapping[k]}")

print(f"\n共找到 {len(mapping)} 个字母映射")
