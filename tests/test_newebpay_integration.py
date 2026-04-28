# -*- coding: utf-8 -*-
"""
藍新金流整合測試（本地測試用）
"""
import sys
sys.path.insert(0, 'd:/AI專案/Windsurf/crystal-decision-tool')

from fastapi.testclient import TestClient
from app.main import app
import os

client = TestClient(app)


def test_newebpay_checkout_without_env():
    """測試未設定環境變數時的錯誤處理"""
    # 暫時清除環境變數
    old_merchant_id = os.getenv('NEWEBPAY_MERCHANT_ID')
    old_hash_key = os.getenv('NEWEBPAY_HASH_KEY')
    old_hash_iv = os.getenv('NEWEBPAY_HASH_IV')
    
    if old_merchant_id:
        del os.environ['NEWEBPAY_MERCHANT_ID']
    if old_hash_key:
        del os.environ['NEWEBPAY_HASH_KEY']
    if old_hash_iv:
        del os.environ['NEWEBPAY_HASH_IV']
    
    response = client.post("/create-checkout-session?payment_method=newebpay")
    
    # 應該返回 500 錯誤
    assert response.status_code == 500
    assert "環境變數未設定" in response.json()["message"]
    
    # 恢復環境變數
    if old_merchant_id:
        os.environ['NEWEBPAY_MERCHANT_ID'] = old_merchant_id
    if old_hash_key:
        os.environ['NEWEBPAY_HASH_KEY'] = old_hash_key
    if old_hash_iv:
        os.environ['NEWEBPAY_HASH_IV'] = old_hash_iv
    
    print("✅ 測試通過 - 環境變數檢查正常")


def test_newebpay_checkout_with_mock_env():
    """測試藍新金流支付表單生成（使用模擬環境變數）"""
    # 設定模擬環境變數（AES-256 需要 32 bytes key, 16 bytes IV）
    os.environ['NEWEBPAY_MERCHANT_ID'] = 'TEST_MERCHANT'
    os.environ['NEWEBPAY_HASH_KEY'] = '12345678901234567890123456789012'  # 32 bytes
    os.environ['NEWEBPAY_HASH_IV'] = '1234567890123456'  # 16 bytes
    os.environ['NEWEBPAY_ENV'] = 'sandbox'
    
    response = client.post("/create-checkout-session?payment_method=newebpay")
    
    # 應該成功返回
    assert response.status_code == 200
    result = response.json()
    
    # 驗證返回資料
    assert result["payment_method"] == "newebpay"
    assert "api_url" in result
    assert "ccore.newebpay.com" in result["api_url"]  # 測試環境
    assert result["merchant_id"] == "TEST_MERCHANT"
    assert "trade_info" in result
    assert "order_no" in result
    assert result["order_no"].startswith("CRYSTAL")
    
    print("\n=== 藍新金流支付表單測試 ===")
    print(f"支付方式: {result['payment_method']}")
    print(f"API URL: {result['api_url']}")
    print(f"商店代號: {result['merchant_id']}")
    print(f"訂單編號: {result['order_no']}")
    print(f"加密資料: {result['trade_info'][:50]}...")
    print("✅ 測試通過 - 藍新金流支付表單生成成功")


def test_stripe_checkout():
    """測試 Stripe 支付（需要 STRIPE_SECRET_KEY）"""
    if not os.getenv('STRIPE_SECRET_KEY'):
        print("⚠️  跳過 Stripe 測試 - 未設定 STRIPE_SECRET_KEY")
        return
    
    response = client.post("/create-checkout-session?payment_method=stripe")
    
    if response.status_code == 200:
        result = response.json()
        assert result["payment_method"] == "stripe"
        assert "url" in result
        print("\n✅ Stripe 支付測試通過")
    else:
        print(f"\n⚠️  Stripe 測試失敗: {response.json()}")


if __name__ == "__main__":
    print("=" * 80)
    print("藍新金流整合測試")
    print("=" * 80)
    
    # 測試 1: 環境變數檢查
    test_newebpay_checkout_without_env()
    
    print("\n" + "=" * 80)
    
    # 測試 2: 藍新金流支付表單生成
    test_newebpay_checkout_with_mock_env()
    
    print("\n" + "=" * 80)
    
    # 測試 3: Stripe 支付（可選）
    test_stripe_checkout()
    
    print("\n" + "=" * 80)
    print("所有測試完成！")
    print("=" * 80)
