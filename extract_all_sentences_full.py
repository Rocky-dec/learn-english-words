#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
提取每个单词的所有例句
"""

import re
import json
from bs4 import BeautifulSoup

def extract_all_sentences_from_html(filepath):
    """从HTML中提取所有例句，每个单词提取所有例句"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    soup = BeautifulSoup(content, 'html.parser')
    all_sentences = []
    word_count = 0
    total_example_count = 0
    
    rows = soup.find_all('tr')
    print(f"找到 {len(rows)} 行数据")
    
    for i, row in enumerate(rows):
        tds = row.find_all('td', class_='export-td')
        if len(tds) >= 5:
            try:
                word = tds[1].get_text().strip()
                phonetic = tds[2].get_text().strip()
                level = tds[3].get_text().strip()
                content_td = tds[4]
                
                explain_div = content_td.find('div', class_='explain_wrap_styleless')
                if explain_div:
                    # 查找该单词的所有例句
                    line_spans = explain_div.find_all('span', class_='line')
                    
                    example_count = 0
                    for line_span in line_spans:
                        english = line_span.get_text().strip()
                        
                        # 查找对应的中文翻译
                        chinese = ""
                        parent_li = line_span.find_parent('li')
                        if parent_li:
                            exp_span = parent_li.find('span', class_='exp')
                            if exp_span:
                                chinese = exp_span.get_text().strip()
                        
                        if english and len(english) > 5:
                            all_sentences.append({
                                'word': word,
                                'phonetic': phonetic,
                                'level': level,
                                'english': english,
                                'chinese': chinese
                            })
                            example_count += 1
                            total_example_count += 1
                    
                    if example_count > 0:
                        word_count += 1
                        
                        if word_count % 1000 == 0:
                            print(f"已处理 {word_count} 个单词，共 {total_example_count} 条例句...")
                
            except Exception as e:
                continue
    
    return all_sentences, word_count, total_example_count

# 提取所有例句
print("开始提取所有例句...")
sentences, word_count, total_examples = extract_all_sentences_from_html('Learn english word by sentences.html')

print(f"\n统计结果:")
print(f"有例句的单词数: {word_count}")
print(f"总例句数: {total_examples}")
print(f"平均每单词例句数: {total_examples/word_count:.1f}")

# 保存为JSON
output = {
    'sentences': sentences,
    'categories': {},
    'counts': {'all': len(sentences)}
}

with open('data_full_all_examples.json', 'w', encoding='utf-8') as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print(f"\n已保存到 data_full_all_examples.json")

# 显示一些统计
from collections import Counter
word_example_counts = Counter(s['word'] for s in sentences)
print(f"\n例句数量分布:")
print(f"  只有1条例句的单词: {sum(1 for c in word_example_counts.values() if c == 1)} 个")
print(f"  有2-5条例句的单词: {sum(1 for c in word_example_counts.values() if 2 <= c <= 5)} 个")
print(f"  有6-10条例句的单词: {sum(1 for c in word_example_counts.values() if 6 <= c <= 10)} 个")
print(f"  有10条例句以上的单词: {sum(1 for c in word_example_counts.values() if c > 10)} 个")

# 显示例句最多的前10个单词
print(f"\n例句最多的前10个单词:")
for word, count in word_example_counts.most_common(10):
    print(f"  {word}: {count} 条例句")
