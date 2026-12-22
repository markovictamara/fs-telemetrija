// Nasa staza: izadji iz vozila, stani na ravan teren i ukucaj  loadscript staza.as
#include "races.as"

racesManager races;

void main()
{
    vector3 s = game.getPersonPosition();   // tu je start/cilj

    // x i z u metrima od starta
    double[][] t = {
        {0, 0}, {50, 0}, {80, 20}, {65, 45},
        {35, 35}, {10, 50}, {-25, 40}, {-30, 10}
    };

    double[][] kapije;
    int n = t.length();
    for (int i = 0; i < n; i++)
    {
        int pre = (i + n - 1) % n;
        int sledeca = (i + 1) % n;
        double ugao = atan2(t[sledeca][0] - t[pre][0], t[sledeca][1] - t[pre][1]) * 180.0 / 3.14159265;
        double[] k = {s.x + t[i][0], s.y, s.z + t[i][1], 0, ugao, 0};
        kapije.insertLast(k);
    }

    races.addRace("Nasa staza", kapije, -1);   // -1 = beskonacni krugovi
}
