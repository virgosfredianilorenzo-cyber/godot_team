// Couches musicales synchronisées pour le web. Chaque couche est un fichier de même durée.
// Le changement de niveau attend la mesure suivante. Créer la musique dans un clic : les navigateurs l'exigent.
//
//   const musique = await creerMusique(contexte, fichiers, volumes, { tempo: 88, mesures: 16 });
//   musique.niveau(2); musique.volume(0); musique.arreter();
//
// contexte : new AudioContext() ; fichiers : liste d'ArrayBuffer ; volumes[niveau][couche] : de 0 à 1.
async function creerMusique(contexte, fichiers, volumes, { tempo, mesures, temps = 4 }) {
  await contexte.resume();
  const sons = await Promise.all(fichiers.map((f) => contexte.decodeAudioData(f)));
  const barre = temps * 60 / tempo;
  const general = contexte.createGain();
  general.connect(contexte.destination);
  const debut = contexte.currentTime + 0.05;
  const couches = sons.map((son, i) => {
    const source = contexte.createBufferSource(), gain = contexte.createGain();
    source.buffer = son;
    source.loop = true;
    source.loopEnd = mesures * barre; // la durée musicale, même si le fichier dépasse un peu
    gain.gain.value = volumes[0][i];
    source.connect(gain).connect(general);
    source.start(debut);
    return { source, gain };
  });
  return {
    niveau(n) {
      const maintenant = contexte.currentTime;
      const quand = debut + Math.max(0, Math.ceil((maintenant - debut) / barre)) * barre;
      couches.forEach(({ gain }, i) => {
        gain.gain.cancelScheduledValues(maintenant);
        gain.gain.setTargetAtTime(volumes[n][i], quand, 0.05);
      });
      return quand;
    },
    volume(v) { general.gain.setTargetAtTime(v, contexte.currentTime, 0.05); },
    arreter() { couches.forEach(({ source }) => source.stop()); general.disconnect(); },
  };
}
if (typeof module !== 'undefined' && module.exports) module.exports = { creerMusique };
