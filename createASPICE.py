from JamaAccess import JamaAccess
import sys, os
import json

#  Ver 1.0 2025.6.29  Takahiro Takahahi @ASE


# 認証情報は環境変数にある前提
OAUTH_Flag        = True
Credentials1        = (os.environ.get('JAMA_CLIENT_ID'), os.environ.get('JAMA_CLIENT_SECRET')) 
USER_PASSDATA      = (os.environ.get('JAMA_USER'), os.environ.get('JAMA_PASS'))
JAMA_url           = (os.environ.get('JAMA_URL'))

def post_items( jama_platrom,json_path,proj_id) -> None:

    # 新しいIDマッピング: 元ID → 新ID
    id_map = {}

    # JSON 読み込み
    with open(json_path, "r", encoding="utf-8") as f:
        data_list = json.load(f)

    # sequenceでソート（親→子の順）
    sorted_items = sorted(data_list, key=lambda x: x['location']['sequence'])
    counter = 0
    for item in sorted_items:
        item_type = item['itemType']
        fields = item['fields']
        old_id = item["id"]

        # itemの親IDを取得
        parent_info = item.get("location", {}).get("parent", {})
        parent_id = parent_info.get("item")

        if parent_id: # 親IDが存在する場合
            new_parent_id = id_map.get(parent_id)
            locationItem = {'item': new_parent_id}

        else: #　ルートアイテムをコピーする場合(親IDがいない)
            locationItem={'project':proj_id}  #親のID指定

        itemTypeID=item_type
        dct_fields=fields

        # コピーできないフィールド値を削除
        for k in ['documentKey', 'globalId','progress$132','createdDate','Severity2Controllability','ASIL','testCaseStatus','testRunResults']:
            if k in dct_fields:
                del dct_fields[k]

        child_type_id = item.get('childItemType', 0)

        if "childItemType" in item:
            child_type_id = item['childItemType']
        else:
            child_type_id = 0

        # アイテムをコピー
        retry = True
        retry_count = 0
        while retry:
            try:
                new_id = jama_platform.jama_client.post_item(project=proj_id, item_type_id=itemTypeID,
                                                     child_item_type_id=child_type_id,
                                                     location=locationItem, fields=dct_fields)
            except Exception as e:
                retry_count += 1
                if retry_count < 3:
                    print(f"Retrying to create item {old_id} (attempt {retry_count})...")
                else:
                    print(f"F to create item {old_id} after {retry_count} attempts.")
                    raise
            else:
                retry = False

        counter += 1
        print(f"\rデータを {counter} 件コピーしました", end='', flush=True) 
        # IDマップを更新
        id_map[old_id] = new_id            
    return

def create_aspice_project():

    ret = jama_platform.jama_client.post_projects({
        "isFolder": True,
        "fields": {
            "name": "5. ASPICE",
            "description": "This Folder was created via the API",
        },
    })
    print("Created Project/Folder ID:", ret)

    pkey=jama_platform.jama_client.post_projects({
        "projectKey": "ASPICE",
        "parent" : ret,
        "isFolder": False,
        "fields": {
            "name": "ASPICE Framework"
        },
    })
    print("Created Project ID:", pkey)
    return pkey
        
if __name__ == '__main__':

    jama_platform = JamaAccess(
            JAMA_URL=JAMA_url,
            CREDENTIALS=Credentials1, #Unused here
            USER_PASS=USER_PASSDATA,
            OAUTH_LOGIN=OAUTH_Flag
        )

    p_ret = create_aspice_project()
    aspie_id = p_ret

    # JSONファイルのパス
    json_path = "aspice_auto_items.json"
    post_items( jama_platform,json_path,aspie_id)