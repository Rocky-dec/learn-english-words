#!/usr/bin/env python3
import json

with open('/Users/macbookpro/Trae/Project/Learn english word by sentences/data.json', 'r') as f:
    data = json.load(f)

categories = data.get('categories', {})

# 统计每个类型的单词数量
type_counts = {'all': len(categories), 'cet4': 0, 'cet6': 0, 'toefl': 0, 'ielts': 0}

for word, types in categories.items():
    for t in types:
        if t in type_counts:
            type_counts[t] += 1

print('单词数量统计:')
for t, count in type_counts.items():
    print(f'  {t}: {count}')
