# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name zbus
%global full_version 4.4.0
%global pkgname zbus-4

Name:           rust-zbus-4
Version:        4.4.0
Release:        %autorelease
Summary:        Rust crate "zbus"
License:        MIT
URL:            https://github.com/dbus2/zbus/
#!RemoteAsset:  sha256:bb97012beadd29e654708a0fdb4c84bc046f537aecfde2c3ee0a9e4b4d48c725
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(async-broadcast-0.7/default) >= 0.7.0
Requires:       crate(async-process-2/default) >= 2.2.2
Requires:       crate(async-recursion-1/default) >= 1.1.1
Requires:       crate(async-trait-0.1/default) >= 0.1.80
Requires:       crate(enumflags2-0.7/default) >= 0.7.9
Requires:       crate(enumflags2-0.7/serde) >= 0.7.9
Requires:       crate(event-listener-5/default) >= 5.3.0
Requires:       crate(futures-core-0.3/default) >= 0.3.30
Requires:       crate(futures-sink-0.3/default) >= 0.3.30
Requires:       crate(futures-util-0.3/sink) >= 0.3.30
Requires:       crate(futures-util-0.3/std) >= 0.3.30
Requires:       crate(hex-0.4/default) >= 0.4.3
Requires:       crate(nix-0.29/socket) >= 0.29.0
Requires:       crate(nix-0.29/uio) >= 0.29.0
Requires:       crate(nix-0.29/user) >= 0.29.0
Requires:       crate(ordered-stream-0.2/default) >= 0.2.0
Requires:       crate(rand-0.8/default) >= 0.8.5
Requires:       crate(serde-1/default) >= 1.0.200
Requires:       crate(serde-1/derive) >= 1.0.200
Requires:       crate(serde-repr-0.1/default) >= 0.1.19
Requires:       crate(sha1-0.10/default) >= 0.10.6
Requires:       crate(sha1-0.10/std) >= 0.10.6
Requires:       crate(static-assertions-1/default) >= 1.1.0
Requires:       crate(tracing-0.1/default) >= 0.1.40
Requires:       crate(uds-windows-1/default) >= 1.1.0
Requires:       crate(windows-sys-0.52/default) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-foundation) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-networking) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-networking-winsock) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-networkmanagement) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-networkmanagement-iphelper) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-security-authorization) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-system-memory) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-system-threading) >= 0.52.0
Requires:       crate(xdg-home-1/default) >= 1.1.0
Requires:       crate(zbus-macros-4/default) >= 4.4.0
Requires:       crate(zbus-names-3/default) >= 3.0.0
Requires:       crate(zvariant-4/enumflags2) >= 4.2.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/bus-impl) = %{version}
Provides:       crate(%{pkgname}/p2p) = %{version}

%description
Source code for takopackized Rust crate "zbus"

%package     -n %{name}+async-executor
Summary:        API for D-Bus communication - feature "async-executor"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(async-executor-1/default) >= 1.11.0
Provides:       crate(%{pkgname}/async-executor) = %{version}

%description -n %{name}+async-executor
This metapackage enables feature "async-executor" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-fs
Summary:        API for D-Bus communication - feature "async-fs"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(async-fs-2/default) >= 2.1.2
Provides:       crate(%{pkgname}/async-fs) = %{version}

%description -n %{name}+async-fs
This metapackage enables feature "async-fs" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-io
Summary:        API for D-Bus communication - feature "async-io" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/async-executor) = %{version}
Requires:       crate(%{pkgname}/async-fs) = %{version}
Requires:       crate(%{pkgname}/async-lock) = %{version}
Requires:       crate(%{pkgname}/async-task) = %{version}
Requires:       crate(%{pkgname}/blocking) = %{version}
Requires:       crate(async-io-2/default) >= 2.3.2
Requires:       crate(futures-util-0.3/io) >= 0.3.30
Requires:       crate(futures-util-0.3/sink) >= 0.3.30
Requires:       crate(futures-util-0.3/std) >= 0.3.30
Provides:       crate(%{pkgname}/async-io) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+async-io
This metapackage enables feature "async-io" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+async-lock
Summary:        API for D-Bus communication - feature "async-lock"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(async-lock-3/default) >= 3.3.0
Provides:       crate(%{pkgname}/async-lock) = %{version}

%description -n %{name}+async-lock
This metapackage enables feature "async-lock" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-task
Summary:        API for D-Bus communication - feature "async-task"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(async-task-4/default) >= 4.7.1
Provides:       crate(%{pkgname}/async-task) = %{version}

%description -n %{name}+async-task
This metapackage enables feature "async-task" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking
Summary:        API for D-Bus communication - feature "blocking"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(blocking-1/default) >= 1.6.0
Provides:       crate(%{pkgname}/blocking) = %{version}

%description -n %{name}+blocking
This metapackage enables feature "blocking" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+chrono
Summary:        API for D-Bus communication - feature "chrono"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zvariant-4/chrono) >= 4.2.0
Requires:       crate(zvariant-4/enumflags2) >= 4.2.0
Provides:       crate(%{pkgname}/chrono) = %{version}

%description -n %{name}+chrono
This metapackage enables feature "chrono" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+heapless
Summary:        API for D-Bus communication - feature "heapless"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zvariant-4/enumflags2) >= 4.2.0
Requires:       crate(zvariant-4/heapless) >= 4.2.0
Provides:       crate(%{pkgname}/heapless) = %{version}

%description -n %{name}+heapless
This metapackage enables feature "heapless" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+option-as-array
Summary:        API for D-Bus communication - feature "option-as-array"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zvariant-4/enumflags2) >= 4.2.0
Requires:       crate(zvariant-4/option-as-array) >= 4.2.0
Provides:       crate(%{pkgname}/option-as-array) = %{version}

%description -n %{name}+option-as-array
This metapackage enables feature "option-as-array" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+time
Summary:        API for D-Bus communication - feature "time"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zvariant-4/enumflags2) >= 4.2.0
Requires:       crate(zvariant-4/time) >= 4.2.0
Provides:       crate(%{pkgname}/time) = %{version}

%description -n %{name}+time
This metapackage enables feature "time" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tokio
Summary:        API for D-Bus communication - feature "tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/default) >= 1.37.0
Requires:       crate(tokio-1/fs) >= 1.37.0
Requires:       crate(tokio-1/io-util) >= 1.37.0
Requires:       crate(tokio-1/net) >= 1.37.0
Requires:       crate(tokio-1/process) >= 1.37.0
Requires:       crate(tokio-1/rt) >= 1.37.0
Requires:       crate(tokio-1/sync) >= 1.37.0
Requires:       crate(tokio-1/time) >= 1.37.0
Requires:       crate(tokio-1/tracing) >= 1.37.0
Provides:       crate(%{pkgname}/tokio) = %{version}

%description -n %{name}+tokio
This metapackage enables feature "tokio" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tokio-vsock
Summary:        API for D-Bus communication - feature "tokio-vsock"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/tokio) = %{version}
Requires:       crate(tokio-vsock-0.4/default) >= 0.4.0
Provides:       crate(%{pkgname}/tokio-vsock) = %{version}

%description -n %{name}+tokio-vsock
This metapackage enables feature "tokio-vsock" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+url
Summary:        API for D-Bus communication - feature "url"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zvariant-4/enumflags2) >= 4.2.0
Requires:       crate(zvariant-4/url) >= 4.2.0
Provides:       crate(%{pkgname}/url) = %{version}

%description -n %{name}+url
This metapackage enables feature "url" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+uuid
Summary:        API for D-Bus communication - feature "uuid"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zvariant-4/enumflags2) >= 4.2.0
Requires:       crate(zvariant-4/uuid) >= 4.2.0
Provides:       crate(%{pkgname}/uuid) = %{version}

%description -n %{name}+uuid
This metapackage enables feature "uuid" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+vsock
Summary:        API for D-Bus communication - feature "vsock"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(async-io-2/default) >= 2.3.2
Requires:       crate(vsock-0.5/default) >= 0.5.0
Provides:       crate(%{pkgname}/vsock) = %{version}

%description -n %{name}+vsock
This metapackage enables feature "vsock" for the Rust zbus crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
