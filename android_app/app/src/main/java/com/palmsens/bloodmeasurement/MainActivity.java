package com.palmsens.bloodmeasurement;

import androidx.appcompat.app.AppCompatActivity;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.view.KeyEvent;
import android.widget.Toast;

public class MainActivity extends AppCompatActivity {
    private WebView webView;
    
    // Server รันบนมือถือเครื่องเดียวกัน (ใช้ Termux)
    // localhost = มือถือเครื่องนี้
    private String serverUrl = "http://localhost:5000";  // Server บนมือถือ

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        webView = findViewById(R.id.webview);
        
        // ตั้งค่า WebView
        WebSettings webSettings = webView.getSettings();
        webSettings.setJavaScriptEnabled(true);
        webSettings.setDomStorageEnabled(true);
        webSettings.setLoadWithOverviewMode(true);
        webSettings.setUseWideViewPort(true);
        webSettings.setBuiltInZoomControls(false);
        webSettings.setDisplayZoomControls(false);
        webSettings.setSupportZoom(false);
        webSettings.setDefaultTextEncodingName("utf-8");
        
        // เปิดใช้งาน Cache
        webSettings.setCacheMode(WebSettings.LOAD_DEFAULT);
        
        // เปิดใช้งาน Mixed Content (HTTP + HTTPS)
        webSettings.setMixedContentMode(WebSettings.MIXED_CONTENT_ALWAYS_ALLOW);

        // ตั้งค่า WebViewClient เพื่อให้เปิดลิงก์ใน WebView
        webView.setWebViewClient(new WebViewClient() {
            @Override
            public void onReceivedError(WebView view, int errorCode, String description, String failingUrl) {
                Toast.makeText(MainActivity.this, 
                    "ไม่สามารถเชื่อมต่อ: " + description, 
                    Toast.LENGTH_LONG).show();
            }
        });

        // ตั้งค่า WebChromeClient สำหรับ JavaScript alerts
        webView.setWebChromeClient(new WebChromeClient());

        // โหลด URL
        webView.loadUrl(serverUrl);
    }

    // รองรับปุ่ม Back
    @Override
    public boolean onKeyDown(int keyCode, KeyEvent event) {
        if (keyCode == KeyEvent.KEYCODE_BACK && webView.canGoBack()) {
            webView.goBack();
            return true;
        }
        return super.onKeyDown(keyCode, event);
    }

    // Reload เมื่อ resume
    @Override
    protected void onResume() {
        super.onResume();
        webView.onResume();
    }

    @Override
    protected void onPause() {
        super.onPause();
        webView.onPause();
    }

    @Override
    protected void onDestroy() {
        super.onDestroy();
        webView.destroy();
    }
}
