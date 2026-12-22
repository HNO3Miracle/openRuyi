# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name wl-clipboard-rs
%global full_version 0.9.3
%global pkgname wl-clipboard-rs-0.9

Name:           rust-wl-clipboard-rs-0.9
Version:        0.9.3
Release:        %autorelease
Summary:        Rust crate "wl-clipboard-rs"
License:        MIT OR Apache-2.0
URL:            https://github.com/YaLTeR/wl-clipboard-rs
#!RemoteAsset:  sha256:e9651471a32e87d96ef3a127715382b2d11cc7c8bb9822ded8a7cc94072eb0a3
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(libc-0.2/default) >= 0.2.168
Requires:       crate(log-0.4/default) >= 0.4.11
Requires:       crate(os-pipe-1/default) >= 1.1.0
Requires:       crate(os-pipe-1/io-safety) >= 1.1.0
Requires:       crate(rustix-1/default) >= 1.0.2
Requires:       crate(rustix-1/event) >= 1.0.2
Requires:       crate(rustix-1/fs) >= 1.0.2
Requires:       crate(thiserror-2/default) >= 2.0.0
Requires:       crate(tree-magic-mini-3/default) >= 3.0.0
Requires:       crate(wayland-backend-0.3/default) >= 0.3.11
Requires:       crate(wayland-client-0.31/default) >= 0.31.11
Requires:       crate(wayland-protocols-0.32/client) >= 0.32.9
Requires:       crate(wayland-protocols-0.32/default) >= 0.32.9
Requires:       crate(wayland-protocols-0.32/staging) >= 0.32.9
Requires:       crate(wayland-protocols-wlr-0.3/client) >= 0.3.9
Requires:       crate(wayland-protocols-wlr-0.3/default) >= 0.3.9

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "wl-clipboard-rs"

%package     -n %{name}+dlopen
Summary:        Access to the Wayland clipboard for terminal and other window-less applications - feature "dlopen"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/native-lib) = %{version}
Requires:       crate(wayland-backend-0.3/dlopen) >= 0.3.11
Provides:       crate(%{pkgname}/dlopen) = %{version}

%description -n %{name}+dlopen
This metapackage enables feature "dlopen" for the Rust wl-clipboard-rs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+native-lib
Summary:        Access to the Wayland clipboard for terminal and other window-less applications - feature "native_lib"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(wayland-backend-0.3/client-system) >= 0.3.11
Requires:       crate(wayland-backend-0.3/server-system) >= 0.3.11
Provides:       crate(%{pkgname}/native-lib) = %{version}

%description -n %{name}+native-lib
This metapackage enables feature "native_lib" for the Rust wl-clipboard-rs crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
