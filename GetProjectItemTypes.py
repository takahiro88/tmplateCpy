
from JamaAccess import JamaAccess
import sys, os
import json

#  Ver 1.0 2025.6.29  Takahiro Takahahi @ASE


# 認証情報は環境変数にある前提
OAUTH_Flag        = False
Credentials1        = (os.environ.get('JAMA_CLIENT_ID'), os.environ.get('JAMA_CLIENT_SECRET')) 
USER_PASSDATA      = (os.environ.get('JAMA_USER'), os.environ.get('JAMA_PASS'))
JAMA_url           = (os.environ.get('JAMA_URL'))

if __name__ == '__main__':
     

    auto_platform = JamaAccess(
        JAMA_URL=JAMA_url,
        CREDENTIALS=Credentials1, #Unused here
        USER_PASS=USER_PASSDATA,
        OAUTH_LOGIN=OAUTH_Flag
    )
    
    # auto_platformのget_item_types()の結果を取得
    auto_item_types_data = auto_platform.jama_client.get_item_types()
    
    # JSONファイルに保存
    with open('auto_item_types.txt', 'w', encoding='utf-8') as f:
        for line in auto_item_types_data:
            f.write(f"{line['id']}, {line['typeKey']}, {line['display']}\n")
    with open('auto_item_types.json', 'w', encoding='utf-8') as f:
        json.dump(auto_item_types_data, f, ensure_ascii=False, indent=2)
    
    print("Auto platform item types data saved to auto_item_types.json")

    auto_rel_types_data = auto_platform.jama_client.get_relationship_types()
    with open('auto_rel_types.json', 'w', encoding='utf-8') as f:
        json.dump(auto_rel_types_data, f, ensure_ascii=False, indent=2)

    auto_rel_set_data = auto_platform.jama_client.get_relationship_rule_sets()   
    with open('auto_rel_set_data.json', 'w', encoding='utf-8') as f:
        json.dump(auto_rel_set_data, f, ensure_ascii=False, indent=2)

    auto_projects = auto_platform.jama_client.get_projects()   
    with open('auto_projects.json', 'w', encoding='utf-8') as f:
        json.dump(auto_projects, f, ensure_ascii=False, indent=2)

    print("Jama Accessed")
