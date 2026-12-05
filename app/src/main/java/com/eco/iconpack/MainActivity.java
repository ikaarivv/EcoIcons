package com.eco.iconpack;

import android.app.Activity;
import android.os.Bundle;
import android.view.Gravity;
import android.widget.TextView;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        TextView t = new TextView(this);
        t.setText("Eco Icons\n\nAbrí tu launcher (Smart Launcher, Nova, Lawnchair...)\n"
                + "y elegí \"Eco Icons\" en Ajustes > Iconos / Tema de iconos.");
        t.setGravity(Gravity.CENTER);
        t.setTextSize(18);
        t.setPadding(64, 64, 64, 64);
        setContentView(t);
    }
}
