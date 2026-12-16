"""Respond to sound using the built-in microphone (V2 only).
"""

from typing import Optional, Tuple
from ..microbit import SoundEvent

def current_event() -> Optional[SoundEvent]:
    """Get the last recorded sound event

    Example: ``microphone.current_event()``

    :return: The event, ``SoundEvent('loud')``, ``SoundEvent('quiet')`` or ``SoundEvent('clap')``.
    """
    ...

def was_event(event: SoundEvent) -> bool:
    """Check if a sound was heard at least once since the last call.

    Example: ``microphone.was_event(SoundEvent.LOUD)``

    This call clears the sound history before returning.

    :param event: The event to check for, such as ``SoundEvent.LOUD``, ``SoundEvent.QUIET`` or ``SoundEvent.CLAP``.
    :return: ``True`` if sound was heard at least once since the last call, otherwise ``False``.
    """
    ...

def is_event(event: SoundEvent) -> bool:
    """Check the most recent sound event detected.

    Example: ``microphone.is_event(SoundEvent.LOUD)``

    This call does not clear the sound event history.

    :param event: The event to check for, such as ``SoundEvent.LOUD``, ``SoundEvent.QUIET`` or ``SoundEvent.CLAP``.
    :return: ``True`` if sound was the most recent heard, ``False`` otherwise.
    """
    ...

def get_events() -> Tuple[SoundEvent, ...]:
    """Get the sound event history as a tuple.

    Example: ``microphone.get_events()``

    This call clears the sound history before returning.

    :return: A tuple of the event history with the most recent event last.
    """
    ...

def set_threshold(event: SoundEvent, value: int) -> None:
    """Set the threshold for the ``LOUD`` or ``QUIET`` sound events.

    Example: ``microphone.set_threshold(SoundEvent.LOUD, 250)``

    The ``SoundEvent.LOUD`` event is triggered when the sound level crosses the 
    threshold from "quiet" to "loud", and the ``SoundEvent.QUIET`` event is 
    triggered when the sound level crosses from "loud" to "quiet".

    If the ``SoundEvent.LOUD`` threshold is set lower than the 
    ``SoundEvent.QUIET`` threshold, then the ``SoundEvent.QUIET`` threshold 
    will decrease by one unit below the ``SoundEvent.LOUD`` threshold. If the 
    ``SoundEvent.QUIET`` threshold is set higher than the ``SoundEvent.LOUD``
    threshold, then the ``SoundEvent.LOUD`` threshold will increase by one unit 
    above the ``SoundEvent.QUIET`` threshold.

    :param event: A ``SoundEvent.LOUD`` or ``SoundEvent.QUIET`` event.
    :param value: The threshold level in the range 0-255. Values outside this range will be clamped.
    """
    ...

def sound_level() -> int:
    """Get the sound pressure level in the range 0 to 255.

    Example: ``microphone.sound_level()``

    :return: A representation of the sound pressure level in the range 0 to 255.
    """
    ...

def sound_level_db() -> float:
    """Get the sound pressure level in decibels (dB) in the range of 52.0 to 110.0 dB.

    Example: ``microphone.sound_level_db()``

    :return: A representation of the sound pressure level in decibels (dB) in the range of 52.0 to 110.0 dB.
    """
    ...
