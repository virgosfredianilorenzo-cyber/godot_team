class_name MusiqueCouches
extends Node
## Couches musicales synchronisées pour Godot 4.3 ou plus. À utiliser depuis AudioManager.
## Chaque couche est un .ogg de même durée. Le changement de niveau attend la mesure suivante.

const MUET := -60.0

var _lecteur := AudioStreamPlayer.new()
var _flux := AudioStreamSynchronized.new()
var _volumes: Array = []
var _barre := 0.0
var _niveau := 0
var _mesure := -1


## volumes[niveau][couche] : volume en dB, MUET pour une couche absente.
func preparer(
	fichiers: Array[AudioStreamOggVorbis],
	volumes: Array,
	tempo: float,
	mesures: int,
	temps: int = 4
) -> void:
	_volumes = volumes
	_barre = temps * 60.0 / tempo
	_flux.stream_count = fichiers.size()
	for i in fichiers.size():
		fichiers[i].bpm = tempo
		fichiers[i].bar_beats = temps
		fichiers[i].beat_count = mesures * temps
		fichiers[i].loop = true
		_flux.set_sync_stream(i, fichiers[i])
		_flux.set_sync_stream_volume(i, volumes[0][i])
	_lecteur.stream = _flux
	_lecteur.bus = &"Music"
	add_child(_lecteur)
	_lecteur.play()


func changer_niveau(niveau: int) -> void:
	_niveau = clampi(niveau, 0, _volumes.size() - 1)


func _process(_delta: float) -> void:
	if not _lecteur.playing:
		return
	var mesure := int(_lecteur.get_playback_position() / _barre)
	if mesure == _mesure:
		return
	_mesure = mesure
	for i in _flux.stream_count:
		var cible: float = _volumes[_niveau][i]
		if not is_equal_approx(_flux.get_sync_stream_volume(i), cible):
			create_tween().tween_method(
				func(v: float) -> void: _flux.set_sync_stream_volume(i, v),
				_flux.get_sync_stream_volume(i),
				cible,
				0.15
			)
