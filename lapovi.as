// Belezi polozaj i brzinu vozila 20 puta u sekundi u Angelscript.log
// Pokretanje u konzoli igre:  loadscript lapovi.as
float t = 0;
float since = 0;

void main()
{
    game.log("FSLOG_START");
}

void frameStep(float dt)
{
    t += dt;
    since += dt;
    if (since < 0.05) return;
    since = 0;

    BeamClass@ actor = game.getCurrentTruck();
    if (actor is null) return;

    vector3 p = actor.getPosition();
    game.log("FSLOG," + t + "," + p.x + "," + p.z + "," + actor.getSpeed());
}
