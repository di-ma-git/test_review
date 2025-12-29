from enum import Enum


class EFD(Enum):
    happy_path_with_preview_activities_ids = ['Event_1oxs66t', 'Activity_1ns6mx1',
                                              'Event_1sv1so3', 'Activity_1pygu1z',
                                              'Event_1k45zgv', 'Activity_0cqi4ze',
                                              'Activity_0z1htd3', 'Activity_0c6kf5b',
                                              'Activity_0b5qyki', 'Activity_0kv6bdr',
                                              'Activity_1y75ikv', 'Event_0vzmynv']

    happy_path_without_preview_activities_ids = ['Event_0zcnm9i', 'Activity_1pygu1z',
                                              'Event_1k45zgv', 'Activity_0cqi4ze',
                                              'Activity_0z1htd3', 'Activity_0c6kf5b',
                                              'Activity_0b5qyki', 'Activity_0kv6bdr',
                                              'Activity_1y75ikv', 'Event_0vzmynv']

    happy_path_cancel_ids = ['Activity_0rwi5nu', 'Activity_0736ojd',
                             'Gateway_18i74vw', 'Activity_0mmag5d',
                             'Event_0vzmynv']

    happy_path_black_list_ids = ['Activity_0kv6bdr', 'Activity_1nl1y8b',
                                 'Activity_0mmag5d']